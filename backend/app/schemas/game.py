import uuid
from datetime import datetime
from pydantic import BaseModel, ConfigDict

class GameResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: str
    game_type: str
    min_players: int | None = None
    max_players: int | None = None
    min_duration_minutes: int | None = None
    max_duration_minutes: int | None = None
    description: str
    how_to_play: str
    publisher: str | None = None
    image_url: str | None = None
    manual_url: str | None = None
    created_at: datetime
    updated_at: datetime