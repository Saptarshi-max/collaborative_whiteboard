# Quick Start

Minimal steps to run the server and client.

## Prerequisites

- Python 3.13+
- Optional: `uv` for dependency management

## Install

Using uv:

```bash
uv sync
```

Using pip:

```bash
pip install PyQt6 websockets
```

## Run

Start the server:

```bash
uv run python -m src.collaborative_whiteboard.server.main
# or
python -m src.collaborative_whiteboard.server.main
```

Start the client (open multiple windows for collaboration):

```bash
uv run python -m src.collaborative_whiteboard.client.main
# or
python -m src.collaborative_whiteboard.client.main
```

Default server: ws://localhost:8765.

## Configure

- Server: `src/collaborative_whiteboard/server/config.py`
- Client: `src/collaborative_whiteboard/client/config.py`

Set `SERVER_HOST` to the server machine IP for LAN use.