import os

from PyQt6 import uic
from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import QColorDialog, QFileDialog, QMainWindow

from .canvas import CanvasView
from .network import NetworkManager
from .tools import ToolManager


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Create actions first before loading UI
        self.actionFreehand = QAction("Freehand", self)
        self.actionLine = QAction("Line", self)
        self.actionRectangle = QAction("Rectangle", self)
        self.actionEllipse = QAction("Ellipse", self)
        self.actionColor = QAction("Color", self)

        ui_path = os.path.join(os.path.dirname(__file__), "ui", "main_window.ui")
        uic.loadUi(ui_path, self)  # Load UI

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

        # Add undo/redo actions
        undo_action = self.canvas.undo_stack.createUndoAction(self, "Undo")
        redo_action = self.canvas.undo_stack.createRedoAction(self, "Redo")
        self.toolBar.addAction(undo_action)
        self.toolBar.addAction(redo_action)

        # Add export action
        export_action = QAction("Export PNG", self)
        export_action.triggered.connect(self.export_canvas)
        self.toolBar.addAction(export_action)

        self.network.connect()

    def choose_color(self):
        color = QColorDialog.getColor(self.canvas.current_color, self)
        if color.isValid():
            self.canvas.set_color(color)

    def export_canvas(self):
        file_path, _ = QFileDialog.getSaveFileName(self, "Export Canvas", "", "PNG Files (*.png)")
        if file_path:
            rect = self.canvas.scene.sceneRect()
            image = self.canvas.grab(rect.toRect())
            image.save(file_path, "PNG")
