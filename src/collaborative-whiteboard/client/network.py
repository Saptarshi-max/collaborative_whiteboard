import json
import logging

from PyQt6.QtCore import QObject, QUrl, pyqtSignal
from PyQt6.QtWebSockets import QWebSocket

from .config import SERVER_HOST, SERVER_PORT

logging.basicConfig(level=logging.INFO)

class NetworkManager(QObject):
    message_received = pyqtSignal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.websocket = QWebSocket()
        self.websocket.connected.connect(self.on_connected)
        self.websocket.disconnected.connect(self.on_disconnected)
        self.websocket.textMessageReceived.connect(self.on_message)
        self.websocket.error.connect(self.on_error)

    def connect(self):
        url = QUrl(f"ws://{SERVER_HOST}:{SERVER_PORT}")
        self.websocket.open(url)

    def send_message(self, action: str, data: dict | None = None):
        msg = {"action": action}
        if data:
            msg["data"] = data
        self.websocket.sendTextMessage(json.dumps(msg))

    def on_connected(self):
        logging.info("Connected to server")

    def on_disconnected(self):
        logging.warning("Disconnected from server. Attempting reconnect...")
        self.connect()  # Auto-reconnect

    def on_error(self, error):
        logging.error(f"WebSocket error: {self.websocket.errorString()}")

    def on_message(self, message: str):
        try:
            data = json.loads(message)
            self.message_received.emit(data)
        except json.JSONDecodeError:
            logging.error("Invalid JSON received")
