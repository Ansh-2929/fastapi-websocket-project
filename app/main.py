import sys
import os
from fastapi import FastAPI
from app.routers import rooms, autocomplete, websocket
from app.models.database import database

# Ensure app module is discoverable
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

app = FastAPI(title="Real-Time Pair Programming Backend")

@app.get("/")
async def root():
    """Root endpoint to verify backend is running."""
    return {"message": "Pair Programming Backend is running", "status": "ok"}

# Routers
app.include_router(rooms.router, prefix="/rooms", tags=["rooms"])
app.include_router(autocomplete.router, tags=["autocomplete"])
# Register websocket router with no additional prefix to ensure exact /ws/{room_id} matching
app.include_router(websocket.router, tags=["websocket"])

@app.on_event("startup")
async def startup():
    """Connect to database on startup."""
    await database.connect()

@app.on_event("shutdown")
async def shutdown():
    """Disconnect from database on shutdown."""
    await database.disconnect()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
