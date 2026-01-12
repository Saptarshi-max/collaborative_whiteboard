import pytest
from src.collaborative_whiteboard.client.models import DrawingItem, AddItemCommand
from PyQt6.QtCore import QPointF
from PyQt6.QtGui import QColor

def test_drawing_item():
    color = QColor('red')
    item = DrawingItem('line', color, 2, {'start': QPointF(0, 0), 'end': QPointF(10, 10)})
    assert item.type == 'line'
    assert item.color == color
    json_data = item.to_json()
    assert json_data['type'] == 'line'
    restored = DrawingItem.from_json(json_data)
    assert restored.type == item.type

def test_add_item_command():
    # Mock canvas
    class MockCanvas:
        def __init__(self):
            self.items = {}
        def add_item_to_scene(self, item):
            self.items[item.id] = item
        def remove_item_from_scene(self, item_id):
            if item_id in self.items:
                del self.items[item_id]

    canvas = MockCanvas()
    item = DrawingItem('line', QColor('blue'), 3, {'start': QPointF(0, 0), 'end': QPointF(5, 5)})
    command = AddItemCommand(canvas, item)
    command.redo()
    assert item.id in canvas.items
    command.undo()
    assert item.id not in canvas.items
