from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from utils.connection_manager import manager

router = APIRouter()

@router.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await manager.connect(ws)
    try:
        while True:
            msg = await ws.receive_text()
            await manager.broadcast(f"User: {msg}")
    except WebSocketDisconnect:
        manager.disconnect(ws)
