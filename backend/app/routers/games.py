import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.game import GameResponse
from app.services import game_service

router = APIRouter(prefix="/games", tags=["Games"])

@router.get("", response_model=list[GameResponse])
def list_games(db: Session = Depends(get_db)):
    return game_service.list_games(db)

@router.get("/{game_id}", response_model=GameResponse)
def get_game(game_id: uuid.UUID, db: Session = Depends(get_db)):
    game = game_service.get_game(db, game_id)
    if game is None:
        raise HTTPException(status_code=404, detail="Jogo não encontrado")
    return game