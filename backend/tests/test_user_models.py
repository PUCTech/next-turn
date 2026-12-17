import uuid
from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import delete, func, inspect, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import engine
from app.models.user import User
from app.models.user_session import UserSession


@pytest.fixture
def db():
    conn = engine.connect()
    trans = conn.begin()
    session = Session(bind=conn, join_transaction_mode="create_savepoint")
    yield session
    session.close()
    trans.rollback()
    conn.close()


def make_user(**kw):
    data = dict(
        email=f"user-{uuid.uuid4()}@example.com",
        password_hash="$argon2id$fake-hash",
    )
    data.update(kw)
    return User(**data)


def make_session(user_id, **kw):
    now = datetime.now(timezone.utc)
    data = dict(
        user_id=user_id,
        created_at=now,
        expires_at=now + timedelta(hours=24),
    )
    data.update(kw)
    return UserSession(**data)


def persist_user(db, **kw):
    user = make_user(**kw)
    db.add(user)
    db.flush()
    return user


# ---------- users ----------

def test_user_defaults(db):
    user = persist_user(db)
    db.refresh(user)
    assert isinstance(user.id, uuid.UUID)
    assert user.created_at is not None
    assert user.updated_at is not None


def test_user_email_unique_normalized(db):
    persist_user(db, email="usuario@exemplo.com")
    db.add(make_user(email="  USUARIO@Exemplo.COM  "))
    with pytest.raises(IntegrityError):
        db.flush()


def test_user_different_emails_allowed(db):
    persist_user(db, email="a@exemplo.com")
    persist_user(db, email="b@exemplo.com")


@pytest.mark.parametrize("kw", [
    dict(email=""),
    dict(email="   "),
    dict(email=None),
    dict(password_hash=""),
    dict(password_hash="   "),
    dict(password_hash=None),
])
def test_user_invalid_values_rejected(db, kw):
    db.add(make_user(**kw))
    with pytest.raises(IntegrityError):
        db.flush()


def test_user_updated_at_changes_on_update(db):
    user = persist_user(db)
    db.refresh(user)
    before = user.updated_at
    user.password_hash = "$argon2id$another-hash"
    db.flush()
    db.refresh(user)
    assert user.updated_at > before


# ---------- user_sessions ----------

def test_session_defaults(db):
    user = persist_user(db)
    s = UserSession(
        user_id=user.id,
        expires_at=datetime.now(timezone.utc) + timedelta(hours=24),
    )
    db.add(s)
    db.flush()
    db.refresh(s)
    assert isinstance(s.id, uuid.UUID)
    assert s.created_at is not None
    assert s.revoked_at is None
    assert s.expires_at > s.created_at


def test_session_requires_existing_user(db):
    db.add(make_session(uuid.uuid4()))
    with pytest.raises(IntegrityError):
        db.flush()


def test_session_requires_user_id(db):
    db.add(make_session(None))
    with pytest.raises(IntegrityError):
        db.flush()


def test_session_requires_expires_at(db):
    user = persist_user(db)
    db.add(make_session(user.id, expires_at=None))
    with pytest.raises(IntegrityError):
        db.flush()


def test_user_can_have_multiple_sessions(db):
    user = persist_user(db)
    db.add_all([make_session(user.id) for _ in range(3)])
    db.flush()
    db.refresh(user)
    assert len(user.sessions) == 3
    assert all(s.user is user for s in user.sessions)


@pytest.mark.parametrize("delta", [timedelta(0), timedelta(hours=-1)])
def test_session_expires_must_be_after_created(db, delta):
    user = persist_user(db)
    now = datetime.now(timezone.utc)
    db.add(make_session(user.id, created_at=now, expires_at=now + delta))
    with pytest.raises(IntegrityError):
        db.flush()


def test_session_revoked_before_created_rejected(db):
    user = persist_user(db)
    now = datetime.now(timezone.utc)
    db.add(make_session(
        user.id, created_at=now, expires_at=now + timedelta(hours=1),
        revoked_at=now - timedelta(seconds=1),
    ))
    with pytest.raises(IntegrityError):
        db.flush()


@pytest.mark.parametrize("offset", [timedelta(0), timedelta(minutes=30)])
def test_session_revoked_at_or_after_created_accepted(db, offset):
    user = persist_user(db)
    now = datetime.now(timezone.utc)
    db.add(make_session(
        user.id, created_at=now, expires_at=now + timedelta(hours=1),
        revoked_at=now + offset,
    ))
    db.flush()


def test_delete_user_cascades_to_sessions(db):
    user = persist_user(db)
    other = persist_user(db)
    db.add_all([make_session(user.id), make_session(user.id), make_session(other.id)])
    db.flush()

    # Exclusão feita pelo banco (não pelo ORM), exercitando o ON DELETE CASCADE.
    db.execute(delete(User).where(User.id == user.id))
    db.expire_all()

    remaining_user = db.scalar(
        select(func.count()).select_from(UserSession).where(UserSession.user_id == user.id))
    remaining_other = db.scalar(
        select(func.count()).select_from(UserSession).where(UserSession.user_id == other.id))
    assert remaining_user == 0
    assert remaining_other == 1


# ---------- esquema ----------

def test_schema_indexes_and_foreign_key():
    insp = inspect(engine)

    user_indexes = {i["name"]: i for i in insp.get_indexes("users")}
    assert user_indexes["uq_users_email_normalized"]["unique"]

    session_indexes = {i["name"]: i for i in insp.get_indexes("user_sessions")}
    assert session_indexes["ix_user_sessions_user_id"]["column_names"] == ["user_id"]

    fks = insp.get_foreign_keys("user_sessions")
    assert len(fks) == 1
    assert fks[0]["referred_table"] == "users"
    assert fks[0]["constrained_columns"] == ["user_id"]
    assert fks[0]["options"].get("ondelete", "").upper() == "CASCADE"
