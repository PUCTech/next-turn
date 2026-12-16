from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.db.session import engine
from app.models.game import Game
import pytest
import uuid

@pytest.fixture
def db():
    conn = engine.connect()
    trans = conn.begin()
    session = Session(bind=conn, join_transaction_mode="create_savepoint")
    yield session
    session.close()
    trans.rollback()
    conn.close()


def make(**kw):
    data = dict(
        name=f"test-game-{uuid.uuid4()}",
        game_type="cartas",
        description="d",
        how_to_play="h",
    )
    data.update(kw)
    return Game(**data)


def test_defaults_and_optional_nulls(db):
    g = make()
    db.add(g)
    db.flush()
    db.refresh(g)
    assert g.id is not None
    assert g.created_at is not None and g.updated_at is not None
    assert g.min_players is None and g.publisher is None
    assert g.image_url is None and g.manual_url is None


@pytest.mark.parametrize("kw", [
    dict(game_type="xadrez"),
    dict(name="   "),
    dict(description=""),
    dict(how_to_play="  "),
    dict(min_players=0),
    dict(max_players=0),
    dict(min_players=5, max_players=2),
    dict(min_duration_minutes=-1),
    dict(max_duration_minutes=0),
    dict(min_duration_minutes=60, max_duration_minutes=30),
])
def test_invalid_values_rejected(db, kw):
    db.add(make(**kw))
    with pytest.raises(IntegrityError):
        db.flush()


def test_game_type_accepts_both_values(db):
    db.add(make(game_type="tabuleiro"))
    db.add(make(game_type="cartas"))
    db.flush()


def test_name_unique_normalized(db):
    name = f"test-game-{uuid.uuid4()}"

    db.add(make(name=name))
    db.flush()

    db.add(make(name=f"  {name.upper()}  "))
    with pytest.raises(IntegrityError):
        db.flush()


def test_updated_at_changes_on_update(db):
    g = make()
    db.add(g)
    db.flush()
    db.refresh(g)
    before = g.updated_at
    g.publisher = "Mattel"
    db.flush()
    db.refresh(g)
    assert g.updated_at > before