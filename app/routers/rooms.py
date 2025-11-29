"""
Rooms API router for creating, listing, updating, and fetching coding rooms.
"""
from fastapi import APIRouter, HTTPException
from typing import List
from uuid import UUID
from app.schemas.room_schema import RoomCreate, RoomUpdate, RoomOut
from app.services.room_service import RoomService
import logging

logger = logging.getLogger("pairprog.rooms")

router = APIRouter()
service = RoomService()

@router.post("/", response_model=RoomOut)
async def create_room(room: RoomCreate):
    """
    Create a new collaborative room, returning full details including generated UUID.
    """
    try:
        room_obj = await service.create_room(room)
        return room_obj
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{room_id}", response_model=RoomOut)
async def get_room(room_id: UUID):
    """
    Retrieve a room by ID.
    """
    room = await service.get_room(room_id)
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    return room

@router.get("/", response_model=List[RoomOut])
async def list_rooms():
    """
    List all available collaborative rooms.
    """
    return await service.list_rooms()

@router.patch("/{room_id}", response_model=RoomOut)
async def update_room(room_id: UUID, room_update: RoomUpdate):
    """
    Update room fields (partial update by ID).
    """
    updated = await service.update_room(room_id, room_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Room not found or not updated")
    return updated
