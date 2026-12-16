import uuid
from sqlalchemy import select, func
from sqlalchemy.orm import Session
from app.models.game import Game

def list_games(db: Session) -> list[Game]:
    stmt = select(Game).order_by(func.lower(Game.name), Game.name)
    return list(db.scalars(stmt).all())

def get_game(db: Session, game_id: uuid.UUID) -> Game | None:
    return db.get(Game, game_id)