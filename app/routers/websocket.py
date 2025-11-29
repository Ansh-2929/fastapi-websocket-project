"""
WebSocket router for real-time collaborative editing. Broadcasts incoming messages to all clients in the same room.
"""
import logging
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.core.connection_manager import ConnectionManager

logger = logging.getLogger("pairprog.websocket")

router = APIRouter()
manager = ConnectionManager()

@router.websocket("/ws/{room_id}")
async def websocket_endpoint(websocket: WebSocket, room_id: str):
    """
    WebSocket endpoint for real-time code sync in a room; broadcasts all received messages in room.
    """
    await websocket.accept()
    await manager.add_connection(room_id, websocket)
    try:
        while True:
            data = await websocket.receive_text()
            logger.info(f"[Room {room_id}] Received: {data}")
            await manager.broadcast(room_id, data)
    except WebSocketDisconnect:
        await manager.remove_connection(room_id, websocket)
        logger.info(f"[Room {room_id}] Disconnected.")
    except Exception as e:
        logger.error(f"Error in WebSocket room {room_id}: {e}")
