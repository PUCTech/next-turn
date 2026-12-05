import uuid
from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, Index, Integer, Text, func, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Game(Base):
    __tablename__ = "games"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True,
        default=uuid.uuid4, server_default=text("gen_random_uuid()"),
    )
    name: Mapped[str] = mapped_column(Text, nullable=False)
    game_type: Mapped[str] = mapped_column(Text, nullable=False)
    min_players: Mapped[int | None] = mapped_column(Integer)
    max_players: Mapped[int | None] = mapped_column(Integer)
    min_duration_minutes: Mapped[int | None] = mapped_column(Integer)
    max_duration_minutes: Mapped[int | None] = mapped_column(Integer)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    how_to_play: Mapped[str] = mapped_column(Text, nullable=False)
    publisher: Mapped[str | None] = mapped_column(Text)
    image_url: Mapped[str | None] = mapped_column(Text)
    manual_url: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.clock_timestamp(),
    )

    __table_args__ = (
        CheckConstraint("btrim(name) <> ''", name="ck_games_name_not_blank"),
        CheckConstraint("btrim(description) <> ''", name="ck_games_description_not_blank"),
        CheckConstraint("btrim(how_to_play) <> ''", name="ck_games_how_to_play_not_blank"),
        CheckConstraint("game_type IN ('tabuleiro', 'cartas')", name="ck_games_game_type"),
        CheckConstraint("min_players IS NULL OR min_players > 0", name="ck_games_min_players_positive"),
        CheckConstraint("max_players IS NULL OR max_players > 0", name="ck_games_max_players_positive"),
        CheckConstraint("min_players IS NULL OR max_players IS NULL OR min_players <= max_players",
                        name="ck_games_players_range"),
        CheckConstraint("min_duration_minutes IS NULL OR min_duration_minutes > 0",
                        name="ck_games_min_duration_positive"),
        CheckConstraint("max_duration_minutes IS NULL OR max_duration_minutes > 0",
                        name="ck_games_max_duration_positive"),
        CheckConstraint("min_duration_minutes IS NULL OR max_duration_minutes IS NULL "
                        "OR min_duration_minutes <= max_duration_minutes",
                        name="ck_games_duration_range"),
        Index("uq_games_name_normalized", func.lower(func.btrim(text("name"))), unique=True),
    )