import uuid
from typing import List, Optional
from app.models.room import rooms_table
from app.models.database import database
from app.schemas.room_schema import RoomCreate, RoomUpdate, RoomOut

class RoomService:
    """
    Service for CRUD operations on collaborative rooms stored in the database.
    """
    async def create_room(self, room: RoomCreate) -> RoomOut:
        """
        Create and persist a new room (with generated UUID) in the database.
        """
        room_id = uuid.uuid4()
        values = room.dict()
        values["id"] = room_id
        query = rooms_table.insert().values(**values)
        await database.execute(query)
        result = await self.get_room(room_id)
        return result

    async def get_room(self, room_id) -> Optional[RoomOut]:
        """
        Fetch a room by its UUID from the database.
        """
        query = rooms_table.select().where(rooms_table.c.id == room_id)
        row = await database.fetch_one(query)
        if row:
            return RoomOut(**row)
        return None

    async def list_rooms(self) -> List[RoomOut]:
        """
        List all available rooms in the database.
        """
        query = rooms_table.select()
        rows = await database.fetch_all(query)
        return [RoomOut(**dict(row)) for row in rows]

    async def update_room(self, room_id, room_update: RoomUpdate) -> Optional[RoomOut]:
        """
        Update fields of a room (partial update by UUID).
        """
        update_data = {k: v for k, v in room_update.dict(exclude_unset=True).items() if v is not None}
        if not update_data:
            return await self.get_room(room_id)
        update_data["updated_at"] = None  # will trigger onupdate=func.now()
        query = rooms_table.update().where(rooms_table.c.id == room_id).values(**update_data)
        await database.execute(query)
        return await self.get_room(room_id)
