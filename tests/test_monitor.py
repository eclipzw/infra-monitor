import unittest
from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path
import urllib.error
import monitor
import watch


class MonitorTests(unittest.TestCase):

    @patch("monitor.urllib.request.urlopen")
    def test_http_success(self, mock_urlopen):
        mock_urlopen.return_value.__enter__.return_value.status = 200

        result = monitor.check_service({
            "name": "Test HTTP",
            "type": "http",
            "url": "http://localhost"
        })

        self.assertEqual(result["status"], "UP")

    @patch("monitor.urllib.request.urlopen")
    def test_http_failure(self, mock_urlopen):
        mock_urlopen.side_effect = urllib.error.URLError("Unavailable")

        result = monitor.check_service({
            "name": "Test HTTP",
            "type": "http",
            "url": "http://localhost"
        })

        self.assertEqual(result["status"], "DOWN")

    @patch("monitor.socket.create_connection")
    def test_tcp_success(self, mock_socket):
        result = monitor.check_service({
            "name": "Test TCP",
            "type": "tcp",
            "host": "127.0.0.1",
            "port": 8000
        })

        self.assertEqual(result["status"], "UP")

    @patch("monitor.socket.create_connection")
    def test_tcp_failure(self, mock_socket):
        mock_socket.side_effect = ConnectionRefusedError()

        result = monitor.check_service({
            "name": "Test TCP",
            "type": "tcp",
            "host": "127.0.0.1",
            "port": 8000
        })

        self.assertEqual(result["status"], "DOWN")

    def test_save_incident(self):
        with TemporaryDirectory() as folder:
            with patch.object(watch, "BASE_DIR", Path(folder)):
                watch.save_incident({
                    "timestamp": "2026-01-01T10:00:00",
                    "service": "Test",
                    "status": "DOWN"
                }, "UP")

                self.assertTrue(
                    (Path(folder) / "logs" / "incidents.csv").exists()
                )


if __name__ == "__main__":
    unittest.main()
