"""
SQLAlchemy definition for the collaborative Room entity.
Tracks metadata and live code state for shared coding sessions.
"""
from sqlalchemy import Table, Column, String, Text, DateTime, Boolean, func
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.models.database import metadata

rooms_table = Table(
    "rooms",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True, default=uuid.uuid4),
    Column("name", String, nullable=False),
    Column("code", Text, nullable=False, default=""),
    Column("language", String, nullable=False, default="python"),
    Column("ai_presence", Boolean, nullable=False, default=False),
    Column("created_at", DateTime, server_default=func.now(), nullable=False),
    Column("updated_at", DateTime, server_default=func.now(), onupdate=func.now(), nullable=False),
)
