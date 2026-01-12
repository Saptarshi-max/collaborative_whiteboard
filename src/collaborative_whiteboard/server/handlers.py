import logging

from websockets import WebSocketServerProtocol

from .config import MAX_CLIENTS

logging.basicConfig(level=logging.INFO)

CLIENTS = set()

async def handler(websocket: WebSocketServerProtocol):
    if len(CLIENTS) >= MAX_CLIENTS:
        await websocket.close(reason="Server full")
        return
    CLIENTS.add(websocket)
    logging.info(f"Client connected: {len(CLIENTS)} total")
    try:
        async for message in websocket:
            await broadcast(message)
    except Exception as e:
        logging.error(f"Error: {e}")
    finally:
        CLIENTS.remove(websocket)
        logging.info(f"Client disconnected: {len(CLIENTS)} total")

async def broadcast(message: str):
    disconnected = []
    for ws in CLIENTS:
        try:
            await ws.send(message)
        except Exception:
            disconnected.append(ws)
    for ws in disconnected:
        CLIENTS.discard(ws)
