import uuid
from dataclasses import dataclass

from PyQt6.QtCore import QPointF
from PyQt6.QtGui import QColor, QUndoCommand


@dataclass
class DrawingItem:
    id: str
    type: str
    color: QColor
    width: int
    data: dict

    def __init__(self, item_type: str, color: QColor, width: int, data: dict):
        self.id = str(uuid.uuid4())
        self.type = item_type
        self.color = color
        self.width = width
        self.data = data

    def to_json(self) -> dict:
        data = self.data.copy()
        if 'points' in data:
            data['points'] = [[p.x(), p.y()] for p in data['points']]
        if 'start' in data:
            data['start'] = [data['start'].x(), data['start'].y()]
        if 'end' in data:
            data['end'] = [data['end'].x(), data['end'].y()]
        return {
            "id": self.id,
            "type": self.type,
            "color": self.color.name(),
            "width": self.width,
            "data": data
        }

    @classmethod
    def from_json(cls, json_data: dict) -> 'DrawingItem':
        item_type = json_data['type']
        color = QColor(json_data['color'])
        width = json_data['width']
        data = json_data['data']
        if 'points' in data:
            data['points'] = [QPointF(x, y) for x, y in data['points']]
        if 'start' in data:
            data['start'] = QPointF(data['start'][0], data['start'][1])
        if 'end' in data:
            data['end'] = QPointF(data['end'][0], data['end'][1])
        return cls(item_type, color, width, data)


class AddItemCommand(QUndoCommand):
    def __init__(self, canvas, item: DrawingItem):
        super().__init__()
        self.canvas = canvas
        self.item = item

    def redo(self):
        self.canvas.add_item_to_scene(self.item)

    def undo(self):
        self.canvas.remove_item_from_scene(self.item.id)
