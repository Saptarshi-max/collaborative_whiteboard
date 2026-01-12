# User Guide

How to use the Collaborative Whiteboard app.

## Getting Started

1. Run the server (see README).
2. Launch the client app. Open multiple instances for collaboration.

## Drawing Tools

- **Freehand**: Draw freeform lines.
- **Line**: Draw straight lines.
- **Rectangle**: Draw rectangles.
- **Ellipse**: Draw ellipses.
- **Color**: Choose pen color.
- **Width**: Adjust pen width (not implemented yet, uses default).

## Canvas Controls

- **Zoom**: Use mouse wheel to zoom in/out.
- **Pan**: Hold middle mouse button and drag to pan.
- **Undo/Redo**: Use toolbar buttons to undo or redo actions.
- **Export**: Save the canvas as a PNG file.

## Collaboration

- By default, connects to localhost.
- To collaborate over a network, change `SERVER_HOST` in the client config to the server's IP address.

## Troubleshooting

- Cannot connect: verify server is running, host/port, firewall.
- Missing dependencies: install PyQt6 and websockets.
- Sync issues: check server logs and restart clients.

## Customization

- Server settings: `src/collaborative_whiteboard/server/config.py`
- Client defaults: `src/collaborative_whiteboard/client/config.py`