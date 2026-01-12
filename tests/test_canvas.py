import pytest
from unittest.mock import Mock
from PyQt6.QtCore import QPointF
from PyQt6.QtGui import QColor

from src.collaborative_whiteboard.client.models import DrawingItem
from src.collaborative_whiteboard.client.canvas import CanvasView


def test_canvas_creation():
    # Mock network manager
    network = Mock()
    canvas = CanvasView(network)
    assert canvas.scene is not None
    assert canvas.network == network
    assert canvas.undo_stack is not None


def test_canvas_set_tool():
    network = Mock()
    canvas = CanvasView(network)
    canvas.set_tool("rectangle")
    assert canvas.current_tool == "rectangle"


def test_canvas_set_color():
    network = Mock()
    canvas = CanvasView(network)
    color = QColor("#ff0000")
    canvas.set_color(color)
    assert canvas.current_color == color


def test_add_item_to_scene():
    network = Mock()
    canvas = CanvasView(network)
    item = DrawingItem("line", QColor("#000000"), 2, {"start": QPointF(0, 0), "end": QPointF(10, 10)})
    canvas.add_item_to_scene(item)
    assert item.id in canvas.item_map
    assert len(canvas.scene.items()) > 0  # Should have added graphics item


def test_update_item_in_scene():
    network = Mock()
    canvas = CanvasView(network)
    item = DrawingItem("rect", QColor("#000000"), 2, {"start": QPointF(0, 0), "end": QPointF(10, 10)})
    canvas.add_item_to_scene(item)
    item.data["end"] = QPointF(20, 20)
    canvas.update_item_in_scene(item)
    # Check that the graphics item was updated
    graphics_item = canvas.item_map[item.id]
    rect = graphics_item.rect()
    assert rect.width() == 20
    assert rect.height() == 20