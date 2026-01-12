# API Protocol

This describes the WebSocket messages used for synchronizing drawing actions between clients.

## Connection

- Connect to `ws://<host>:<port>` (default: `ws://localhost:8765`)
- No authentication required.

## Message Format

All messages are JSON objects with this structure:

```json
{
  "action": "string",
  "data": { /* action-specific data */ }
}
```

## Actions

### start_item
Sent when starting a new drawing item (e.g., freehand path).

```json
{
  "action": "start_item",
  "data": {
    "id": "uuid",
    "type": "path",
    "color": "#000000",
    "width": 2,
    "data": { "points": [[x, y]] }
  }
}
```

### update_item
Sent to update an ongoing item (add points or change end position).

```json
{
  "action": "update_item",
  "data": {
    "id": "uuid",
    "add_point": [x, y]  // or "end": [x, y]
  }
}
```

### end_item
Sent when finishing a drawing item.

```json
{
  "action": "end_item",
  "data": { "id": "uuid" }
}
```

### add_item
Sent for completed shapes (lines, rectangles, ellipses).

```json
{
  "action": "add_item",
  "data": {
    "id": "uuid",
    "type": "line",  // or "rect", "ellipse"
    "color": "#000000",
    "width": 2,
    "data": { "start": [x, y], "end": [x, y] }
  }
}
```
  }}
  ```

- `add_item`: add shape (line/rect/ellipse)
  ```json
  { "action": "add_item", "data": {
    "id": "uuid", "type": "rect",
    "color": "#ff0000", "width": 3,
    "data": { "start": [x,y], "end": [x2,y2] }
  }}
  ```

- `end_item`: finish drawing
  ```json
  { "action": "end_item", "data": { "id": "uuid" } }
  ```

## Notes

- Server broadcasts client messages to other clients.
- Unknown actions are ignored.