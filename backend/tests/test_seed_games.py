import uuid

import pytest
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db.session import engine
from app.models.game import Game
from scripts.seed_games import load_games, seed, validate


@pytest.fixture
def db():
    conn = engine.connect()
    trans = conn.begin()
    session = Session(bind=conn, join_transaction_mode="create_savepoint")
    yield session
    session.close()
    trans.rollback()
    conn.close()


def make_item(**kw):
    data = {
        "name": f"seed-test-{uuid.uuid4()}",
        "game_type": "cartas",
        "description": "descrição",
        "how_to_play": "como jogar",
    }
    data.update(kw)
    return data


def count_games(db):
    return db.scalar(select(func.count()).select_from(Game))


# --- arquivo de dados ---------------------------------------------------

def test_seed_file_is_valid():
    games = load_games()
    assert 10 <= len(games) <= 15
    for item in games:
        validate(item)
        assert item["sources"], f"{item['name']} sem fontes"
        assert all(s.get("url") for s in item["sources"])
    names = [g["name"].strip().lower() for g in games]
    assert len(names) == len(set(names))


# --- validação -----------------------------------------------------------

@pytest.mark.parametrize("override", [
    {"name": "   "},
    {"description": ""},
    {"how_to_play": None},
    {"game_type": "dados"},
    {"min_players": 0},
    {"max_duration_minutes": -5},
    {"min_players": 5, "max_players": 2},
    {"min_duration_minutes": 60, "max_duration_minutes": 30},
])
def test_validate_rejects_invalid_items(override):
    with pytest.raises(ValueError):
        validate(make_item(**override))


def test_seed_rejects_duplicate_names_in_file(db):
    a = make_item(name="Jogo X")
    b = make_item(name="  jogo x ")
    with pytest.raises(ValueError):
        seed(db, [a, b])


def test_invalid_item_inserts_nothing(db):
    before = count_games(db)
    with pytest.raises(ValueError):
        seed(db, [make_item(), make_item(game_type="invalido")])
    assert count_games(db) == before


# --- comportamento do script --------------------------------------------

def test_seed_is_idempotent(db):
    games = [make_item(), make_item()]
    before = count_games(db)

    assert seed(db, games) == (2, 0)
    assert count_games(db) == before + 2

    assert seed(db, games) == (0, 2)
    assert count_games(db) == before + 2


def test_seed_updates_existing_game(db):
    item = make_item(description="antiga")
    seed(db, [item])

    item["description"] = "nova"
    assert seed(db, [item]) == (0, 1)

    game = db.scalar(select(Game).where(Game.name == item["name"]))
    assert game.description == "nova"


def test_seed_matches_name_ignoring_case_and_spaces(db):
    item = make_item(name="Jogo Teste Case")
    seed(db, [item])
    before = count_games(db)

    variant = make_item(name="  JOGO teste CASE  ")
    assert seed(db, [variant]) == (0, 1)
    assert count_games(db) == before


def test_unknown_values_are_stored_as_null(db):
    item = make_item(min_duration_minutes=None, max_duration_minutes=None)
    seed(db, [item])

    game = db.scalar(select(Game).where(Game.name == item["name"]))
    assert game.min_duration_minutes is None
    assert game.max_duration_minutes is None
    assert game.min_players is None
    assert game.publisher is None
    assert game.image_url is None
    assert game.manual_url is None


def test_real_seed_file_twice_creates_no_duplicates(db):
    games = load_games()
    seed(db, games)
    after_first = count_games(db)

    created, updated = seed(db, games)
    assert created == 0
    assert updated == len(games)
    assert count_games(db) == after_first