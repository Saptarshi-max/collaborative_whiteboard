import asyncio
import logging

import websockets

from .config import SERVER_HOST, SERVER_PORT
from .handlers import handler

logging.basicConfig(level=logging.INFO)

async def main():
    async with websockets.serve(handler, SERVER_HOST, SERVER_PORT):
        logging.info(f"Server running on ws://{SERVER_HOST}:{SERVER_PORT}")
        await asyncio.Future()  # Run forever

if __name__ == "__main__":
    asyncio.run(main())
