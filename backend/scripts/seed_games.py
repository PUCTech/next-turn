import json
from pathlib import Path

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.models.game import Game

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "games_seed.json"
DB_FIELDS = [
    "name", "game_type", "min_players", "max_players",
    "min_duration_minutes", "max_duration_minutes",
    "description", "how_to_play", "publisher", "image_url", "manual_url",
]
REQUIRED_TEXT = ["name", "game_type", "description", "how_to_play"]
VALID_TYPES = {"tabuleiro", "cartas"}


def load_games(path: Path = DATA_FILE) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))


def validate(item: dict) -> None:
    for field in REQUIRED_TEXT:
        value = item.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Campo obrigatório ausente ou vazio: {field}")
    if item["game_type"] not in VALID_TYPES:
        raise ValueError(f"game_type inválido: {item['game_type']}")
    for lo, hi in (("min_players", "max_players"),
                   ("min_duration_minutes", "max_duration_minutes")):
        for field in (lo, hi):
            v = item.get(field)
            if v is not None and (not isinstance(v, int) or isinstance(v, bool) or v <= 0):
                raise ValueError(f"{field} deve ser inteiro positivo ou null")
        if item.get(lo) is not None and item.get(hi) is not None and item[lo] > item[hi]:
            raise ValueError(f"{lo} não pode ser maior que {hi}")


def seed(db: Session, games: list[dict]) -> tuple[int, int]:
    """Insere ou atualiza os jogos. Não faz commit. Retorna (criados, atualizados)."""
    for item in games:
        validate(item)
    names = [g["name"].strip().lower() for g in games]
    if len(names) != len(set(names)):
        raise ValueError("Há nomes duplicados no arquivo de dados")

    created = updated = 0
    for item in games:
        data = {k: item.get(k) for k in DB_FIELDS}  # ausente -> None
        data["name"] = data["name"].strip()
        existing = db.scalar(
            select(Game).where(func.lower(func.btrim(Game.name)) == data["name"].lower())
        )
        if existing:
            for k, v in data.items():
                setattr(existing, k, v)
            updated += 1
        else:
            db.add(Game(**data))
            created += 1
    db.flush()
    return created, updated


def main() -> None:
    games = load_games()
    with SessionLocal() as db:
        created, updated = seed(db, games)
        db.commit()
    print(f"Criados: {created} | Atualizados: {updated}")


if __name__ == "__main__":
    main()