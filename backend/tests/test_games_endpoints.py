import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete
from sqlalchemy.orm import Session

from app.db.session import engine, get_db
from app.main import app
from app.models.game import Game


# ---------- Fixtures ----------

@pytest.fixture
def db():
    """Sessão dentro de uma transação que sempre sofre rollback.
    Nada do que os testes criarem ou apagarem fica no banco."""
    conn = engine.connect()
    trans = conn.begin()
    session = Session(bind=conn, join_transaction_mode="create_savepoint")
    yield session
    session.close()
    trans.rollback()
    conn.close()


@pytest.fixture
def client(db):
    app.dependency_overrides[get_db] = lambda: db
    yield TestClient(app)
    app.dependency_overrides.clear()


def make_game(db: Session, **overrides) -> Game:
    data = {
        "name": f"Jogo {uuid.uuid4()}",
        "game_type": "tabuleiro",
        "description": "Descrição do jogo",
        "how_to_play": "Como jogar",
    }
    data.update(overrides)
    game = Game(**data)
    db.add(game)
    db.flush()
    db.refresh(game)
    return game


@pytest.fixture
def empty_catalog(db):
    """Esvazia a tabela só dentro da transação (o rollback desfaz)."""
    db.execute(delete(Game))
    db.flush()


# ---------- GET /games ----------

def test_list_games_returns_empty_list_when_no_games(client, empty_catalog):
    response = client.get("/games")

    assert response.status_code == 200
    assert response.json() == []


def test_list_games_returns_registered_games(client, db, empty_catalog):
    make_game(db, name="Catan")
    make_game(db, name="Uno", game_type="cartas")

    response = client.get("/games")

    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, list)
    assert {g["name"] for g in body} == {"Catan", "Uno"}


def test_list_games_ordered_alphabetically_by_name(client, db, empty_catalog):
    make_game(db, name="Catan")
    make_game(db, name="azul")        # minúscula: deve vir antes de "Catan"
    make_game(db, name="Brass")

    response = client.get("/games")

    assert response.status_code == 200
    names = [g["name"] for g in response.json()]
    assert names == ["azul", "Brass", "Catan"]


# ---------- GET /games/{game_id} ----------

def test_get_game_returns_game_details(client, db):
    game = make_game(
        db,
        name="Catan",
        game_type="tabuleiro",
        min_players=3,
        max_players=4,
        min_duration_minutes=60,
        max_duration_minutes=120,
        description="Colonize a ilha",
        how_to_play="Role os dados e colete recursos",
        publisher="Devir",
        image_url="https://exemplo.com/catan.png",
        manual_url="https://exemplo.com/catan.pdf",
    )

    response = client.get(f"/games/{game.id}")

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == str(game.id)
    assert body["name"] == "Catan"
    assert body["game_type"] == "tabuleiro"
    assert body["min_players"] == 3
    assert body["max_players"] == 4
    assert body["min_duration_minutes"] == 60
    assert body["max_duration_minutes"] == 120
    assert body["description"] == "Colonize a ilha"
    assert body["how_to_play"] == "Role os dados e colete recursos"
    assert body["publisher"] == "Devir"
    assert body["image_url"] == "https://exemplo.com/catan.png"
    assert body["manual_url"] == "https://exemplo.com/catan.pdf"


def test_get_game_unknown_optional_fields_are_null(client, db):
    game = make_game(db, name="Jogo Mínimo")

    response = client.get(f"/games/{game.id}")

    assert response.status_code == 200
    body = response.json()
    for field in (
        "min_players",
        "max_players",
        "min_duration_minutes",
        "max_duration_minutes",
        "publisher",
        "image_url",
        "manual_url",
    ):
        assert field in body       # a chave existe...
        assert body[field] is None  # ...e vale null


def test_list_games_unknown_optional_fields_are_null(client, db, empty_catalog):
    make_game(db, name="Jogo Mínimo")

    item = client.get("/games").json()[0]

    assert item["publisher"] is None
    assert item["min_players"] is None


def test_get_game_not_found_returns_404(client):
    response = client.get(f"/games/{uuid.uuid4()}")

    assert response.status_code == 404


@pytest.mark.parametrize("invalid_id", ["abc", "123", "not-a-uuid", "1234-5678"])
def test_get_game_invalid_uuid_returns_422(client, invalid_id):
    response = client.get(f"/games/{invalid_id}")

    assert response.status_code == 422


# ---------- Acesso público e documentação ----------

def test_endpoints_are_public(client, db):
    """Nenhum header de autenticação é enviado e o acesso funciona."""
    game = make_game(db)

    assert client.get("/games").status_code == 200
    assert client.get(f"/games/{game.id}").status_code == 200


def test_endpoints_are_in_openapi_docs(client):
    response = client.get("/openapi.json")

    assert response.status_code == 200
    paths = response.json()["paths"]
    assert "get" in paths["/games"]
    assert "get" in paths["/games/{game_id}"]

    # sem exigência de autenticação
    assert "security" not in paths["/games"]["get"]
    assert "security" not in paths["/games/{game_id}"]["get"]