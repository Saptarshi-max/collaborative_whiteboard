from PyQt6.QtCore import QPointF, QRectF, Qt
from PyQt6.QtGui import QBrush, QColor, QPainterPath, QPen, QUndoStack
from PyQt6.QtWidgets import (
    QGraphicsEllipseItem,
    QGraphicsLineItem,
    QGraphicsPathItem,
    QGraphicsRectItem,
    QGraphicsScene,
    QGraphicsView,
)

from .config import CANVAS_HEIGHT, CANVAS_WIDTH, DEFAULT_COLOR, DEFAULT_WIDTH
from .models import AddItemCommand, DrawingItem


class CanvasView(QGraphicsView):
    def __init__(self, network_manager, parent=None):
        super().__init__(parent)
        self.scene = QGraphicsScene(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT)
        self.setScene(self.scene)
        self.setDragMode(QGraphicsView.DragMode.ScrollHandDrag)  # Enable panning
        self.network = network_manager
        self.undo_stack = QUndoStack(self)
        self.current_tool = 'freehand'
        self.current_color = QColor(DEFAULT_COLOR)
        self.current_width = DEFAULT_WIDTH
        self.current_item = None  # For ongoing drawing
        self.item_map = {}  # ID to QGraphicsItem for updates

        self.network.message_received.connect(self.handle_message)

    def set_tool(self, tool: str):
        self.current_tool = tool

    def set_color(self, color: QColor):
        self.current_color = color

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            pos = self.mapToScene(event.pos())
            if self.current_tool == 'freehand':
                self.start_freehand(pos)
            elif self.current_tool in ['line', 'rect', 'ellipse']:
                self.start_shape(pos)
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self.current_item:
            pos = self.mapToScene(event.pos())
            if self.current_tool == 'freehand':
                self.update_freehand(pos)
            else:
                self.update_shape(pos)
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self.current_item:
            if self.current_tool == 'freehand':
                self.end_freehand()
            else:
                self.end_shape()
        super().mouseReleaseEvent(event)

    def wheelEvent(self, event):
        # Zooming
        factor = 1.15 if event.angleDelta().y() > 0 else 1 / 1.15
        self.scale(factor, factor)

    def start_freehand(self, pos: QPointF):
        item_data = DrawingItem('path', self.current_color, self.current_width, {'points': [pos]})
        self.network.send_message("start_item", item_data.to_json())
        self.add_item_to_scene(item_data)  # Local preview

    def update_freehand(self, pos: QPointF):
        if self.current_item and 'points' in self.current_item.data:
            self.current_item.data['points'].append(pos)
            self.network.send_message("update_item", {"id": self.current_item.id, "add_point": [pos.x(), pos.y()]})
            self.update_item_in_scene(self.current_item)

    def end_freehand(self):
        self.network.send_message("end_item", {"id": self.current_item.id})
        self.undo_stack.push(AddItemCommand(self, self.current_item))
        self.current_item = None

    def start_shape(self, pos: QPointF):
        item_data = DrawingItem(self.current_tool, self.current_color, self.current_width, {'start': pos, 'end': pos})
        self.network.send_message("add_item", item_data.to_json())
        self.add_item_to_scene(item_data)

    def update_shape(self, pos: QPointF):
        self.current_item.data['end'] = pos
        self.network.send_message("update_item", {"id": self.current_item.id, "end": [pos.x(), pos.y()]})
        self.update_item_in_scene(self.current_item)

    def end_shape(self):
        self.undo_stack.push(AddItemCommand(self, self.current_item))
        self.current_item = None  # Shapes are atomic after release

    def handle_message(self, msg: dict):
        action = msg.get("action")
        data = msg.get("data")
        if action in ["add_item", "start_item"]:
            item = DrawingItem.from_json(data)
            self.add_item_to_scene(item)
        elif action == "update_item":
            item_id = data["id"]
            if item_id in self.item_map:
                item = self.item_map[item_id].data(0)  # Get DrawingItem from graphics item data
                if "add_point" in data:
                    item.data['points'].append(QPointF(*data["add_point"]))
                elif "end" in data:
                    item.data['end'] = QPointF(*data["end"])
                self.update_item_in_scene(item)
        elif action == "end_item":
            pass  # No-op; just signals completion

    def add_item_to_scene(self, item: DrawingItem):
        pen = QPen(item.color, item.width, Qt.PenStyle.SolidLine)
        graphics_item = None
        if item.type == 'path':
            path = QPainterPath()
            if item.data['points']:
                path.moveTo(item.data['points'][0])
                for p in item.data['points'][1:]:
                    path.lineTo(p)
            graphics_item = QGraphicsPathItem(path)
        elif item.type == 'line':
            graphics_item = QGraphicsLineItem(item.data['start'].x(), item.data['start'].y(), item.data['end'].x(), item.data['end'].y())
        elif item.type == 'rect':
            rect = QRectF(item.data['start'], item.data['end'])
            graphics_item = QGraphicsRectItem(rect)
        elif item.type == 'ellipse':
            rect = QRectF(item.data['start'], item.data['end'])
            graphics_item = QGraphicsEllipseItem(rect)

        if graphics_item:
            graphics_item.setPen(pen)
            # Only set brush for filled shapes, not for lines or paths
            if item.type in ['rect', 'ellipse']:
                graphics_item.setBrush(QBrush(Qt.BrushStyle.NoBrush))
            graphics_item.setData(0, item)  # Store model in item
            self.scene.addItem(graphics_item)
            self.item_map[item.id] = graphics_item
            self.current_item = item  # For ongoing updates

    def update_item_in_scene(self, item: DrawingItem):
        graphics_item = self.item_map.get(item.id)
        if not graphics_item:
            return
        if item.type == 'path':
            path = QPainterPath()
            if item.data['points']:
                path.moveTo(item.data['points'][0])
                for p in item.data['points'][1:]:
                    path.lineTo(p)
            graphics_item.setPath(path)
        elif item.type == 'line':
            graphics_item.setLine(item.data['start'].x(), item.data['start'].y(), item.data['end'].x(), item.data['end'].y())
        elif item.type == 'rect':
            rect = QRectF(item.data['start'], item.data['end'])
            graphics_item.setRect(rect)
        elif item.type == 'ellipse':
            rect = QRectF(item.data['start'], item.data['end'])
            graphics_item.setRect(rect)

    def remove_item_from_scene(self, item_id: str):
        if item_id in self.item_map:
            item = self.item_map[item_id]
            self.scene.removeItem(item)
            del self.item_map[item_id]
