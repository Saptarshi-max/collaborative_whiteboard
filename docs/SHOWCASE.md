# Building a Lightweight Collaborative Whiteboard (PyQt6 + WebSockets)

A practical desktop app for real‑time drawing on trusted local networks.

## Why This Project

- Fast native UI without a browser
- Real‑time collaboration on LAN
- Small, understandable codebase

## What It Does

- Desktop client (PyQt6) with tools: freehand, line, rectangle, ellipse
- WebSocket server (asyncio + websockets) broadcasting drawing updates
- Zoom/pan, undo/redo, PNG export

## Architecture Overview

- Server: broadcasts JSON messages to connected clients
- Client: renders items and syncs via a small network layer
- Message protocol: `start_item`, `update_item`, `add_item`, `end_item` (see docs/API.md)

### Data Flow

1. User draws on canvas
2. Client emits JSON to server
3. Server forwards to other clients
4. Clients render/update items

## Code Walkthrough

- Server entry: [src/collaborative_whiteboard/server/main.py](../src/collaborative_whiteboard/server/main.py)
- Client entry: [src/collaborative_whiteboard/client/main.py](../src/collaborative_whiteboard/client/main.py)
- Canvas: [src/collaborative_whiteboard/client/canvas.py](../src/collaborative_whiteboard/client/canvas.py)
- Network: [src/collaborative_whiteboard/client/network.py](../src/collaborative_whiteboard/client/network.py)
- Models: [src/collaborative_whiteboard/client/models.py](../src/collaborative_whiteboard/client/models.py)

## Run It

```bash
uv sync
uv run python -m src.collaborative_whiteboard.server.main
uv run python -m src.collaborative_whiteboard.client.main
```

LAN collaboration: set `SERVER_HOST` in the client config to the server machine IP.

## Performance & Limits

- Tested up to ~100 clients on typical hardware
- Messages are small JSON payloads; rendering is client‑side

## Design Choices

- PyQt6 for mature desktop UI + tooling
- WebSockets for simple, bidirectional sync
- Local‑only: privacy and low latency

## Next Steps

- Clear canvas and sessions
- Persistence (save/load drawings)
- More tools (eraser, text) and layers

## Presentation Outline

- Problem: quick local collaboration without a browser
- Demo: start server + two clients; draw together
- Architecture: server, client, protocol
- Code snippets: server `websockets.serve`, canvas event handling, JSON message format
- Takeaways: small codebase; easy to extend; useful for teams

## Call to Action

- Try it locally and extend a tool
- Share feedback or ideas via Issues
