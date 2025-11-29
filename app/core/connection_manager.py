import logging
from typing import Dict, Set
from fastapi import WebSocket
from collections import defaultdict
import asyncio

logger = logging.getLogger("pairprog.websocket")

class ConnectionManager:
    """
    Manages WebSocket connections for each room.
    Provides add/remove, send to individual, and broadcast utilities with cleanup.
    """
    def __init__(self):
        self.active_connections: Dict[str, Set[WebSocket]] = defaultdict(set)
        self.lock = asyncio.Lock()

    async def add_connection(self, room_id: str, websocket: WebSocket):
        async with self.lock:
            self.active_connections[room_id].add(websocket)
        logger.info(f"WebSocket connected to room {room_id}.")

    async def remove_connection(self, room_id: str, websocket: WebSocket):
        async with self.lock:
            self.active_connections[room_id].discard(websocket)
            if not self.active_connections[room_id]:
                del self.active_connections[room_id]
        logger.info(f"WebSocket disconnected from room {room_id}.")

    async def send_personal_message(self, message: str, websocket: WebSocket):
        try:
            await websocket.send_text(message)
        except Exception as e:
            logger.warning(f"Failed to send message to WebSocket: {e}")

    async def broadcast(self, room_id: str, message: str):
        async with self.lock:
            to_remove = set()
            for conn in list(self.active_connections.get(room_id, [])):
                try:
                    await conn.send_text(message)
                except Exception as e:
                    logger.warning(f"Failed broadcast to WebSocket; removing. Reason: {e}")
                    to_remove.add(conn)
            for conn in to_remove:
                self.active_connections[room_id].discard(conn)
            if not self.active_connections[room_id]:
                del self.active_connections[room_id]
