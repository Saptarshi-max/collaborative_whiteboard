import pytest
from unittest.mock import Mock, patch
from PyQt6.QtCore import QUrl

from src.collaborative_whiteboard.client.network import NetworkManager


def test_network_creation():
    network = NetworkManager()
    assert network.websocket is not None


def test_send_message():
    network = NetworkManager()
    with patch.object(network.websocket, 'sendTextMessage') as mock_send:
        network.send_message("test_action", {"key": "value"})
        mock_send.assert_called_once()
        args = mock_send.call_args[0][0]
        assert '"action": "test_action"' in args
        assert '"key": "value"' in args


def test_connect():
    network = NetworkManager()
    with patch.object(network.websocket, 'open') as mock_open:
        network.connect()
        mock_open.assert_called_once()
        url = mock_open.call_args[0][0]
        assert isinstance(url, QUrl)
        assert "localhost" in url.toString()
        assert "8765" in url.toString()


def test_on_message():
    network = NetworkManager()
    mock_callback = Mock()
    network.message_received.connect(mock_callback)

    # Simulate receiving a message
    test_message = '{"action": "test", "data": {"info": "test_data"}}'
    network.on_message(test_message)

    mock_callback.assert_called_once_with({"action": "test", "data": {"info": "test_data"}})


def test_on_error():
    network = NetworkManager()
    with patch.object(network.websocket, 'errorString', return_value="Test error"):
        with patch('src.collaborative_whiteboard.client.network.logging') as mock_logging:
            network.on_error("ignored")
            mock_logging.error.assert_called_once_with("WebSocket error: Test error")