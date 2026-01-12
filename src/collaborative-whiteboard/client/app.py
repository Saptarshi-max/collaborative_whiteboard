from PyQt6 import uic
from PyQt6.QtWidgets import QColorDialog, QMainWindow

from .canvas import CanvasView
from .network import NetworkManager
from .tools import ToolManager


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("src/collaborative_whiteboard/client/ui/main_window.ui", self)  # Load UI

        self.network = NetworkManager(self)
        self.canvas = CanvasView(self.network, self)
        self.tool_manager = ToolManager(self.canvas)
        self.setCentralWidget(self.canvas)

        # Connect actions from UI
        self.actionFreehand.triggered.connect(lambda: self.tool_manager.select_tool('freehand'))
        self.actionLine.triggered.connect(lambda: self.tool_manager.select_tool('line'))
        self.actionRectangle.triggered.connect(lambda: self.tool_manager.select_tool('rect'))
        self.actionEllipse.triggered.connect(lambda: self.tool_manager.select_tool('ellipse'))
        self.actionColor.triggered.connect(self.choose_color)

        self.network.connect()

    def choose_color(self):
        color = QColorDialog.getColor(self.canvas.current_color, self)
        if color.isValid():
            self.canvas.set_color(color)
