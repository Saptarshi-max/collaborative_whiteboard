# Architecture

This document outlines the high-level design of the collaborative whiteboard app.

## Overview

The app consists of two main parts: a server for handling connections and a client for the user interface.

- **Server**: Uses asyncio and the websockets library to manage client connections and broadcast drawing messages.
- **Client**: A PyQt6 application with a canvas for drawing, tools for different shapes, and network code to communicate with the server.

## Components

### Server
- `main.py`: Entry point that starts the WebSocket server.
- `handlers.py`: Handles incoming connections, disconnections, and message broadcasting.
- `config.py`: Server configuration like host, port, and max clients.

### Client
- `main.py`: Launches the PyQt application.
- `app.py`: Main window setup, toolbar, and UI connections.
- `canvas.py`: Canvas widget using QGraphicsView for drawing, zoom, pan, and undo/redo.
- `network.py`: WebSocket client for sending and receiving messages.
- `models.py`: Data models for drawing items and commands.
- `tools.py`: Logic for tool selection.
- `config.py`: Client configuration like server address and defaults.

## Data Flow

1. User interacts with the canvas in the client.
2. Drawing actions are sent as JSON messages to the server.
3. Server broadcasts the message to all connected clients.
4. Other clients receive the message and update their canvas accordingly.

For message formats, see [API.md](API.md).