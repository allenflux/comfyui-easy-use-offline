"""Exercise address validation without a network or a ComfyUI instance."""
import importlib.util
from pathlib import Path
import socket
import unittest
from unittest.mock import Mock, patch


path = Path(__file__).resolve().parents[1] / "py/libs/_safe_net.py"
spec = importlib.util.spec_from_file_location("easy_download_policy", path)
net = importlib.util.module_from_spec(spec)
spec.loader.exec_module(net)


class DownloadPolicy(unittest.TestCase):
    def test_resolver_error_is_final(self):
        with patch.object(socket, "getaddrinfo", side_effect=socket.gaierror()):
            with self.assertRaises(ValueError):
                net.validate_remote_url("https://media.example/asset")

    def test_all_addresses_must_be_valid(self):
        good = (0, 0, 0, "", ("8.8.8.8", 443))
        for answers in ([], [good, (0, 0, 0, "", ("invalid", 443))],
                        [good, (0, 0, 0, "", ("127.0.0.1", 443))]):
            with self.subTest(answers=answers), patch.object(socket, "getaddrinfo", return_value=answers):
                with self.assertRaises(ValueError):
                    net.validate_remote_url("https://media.example/asset")

    def test_redirect_requires_a_fresh_check(self):
        session = Mock()
        response = session.request.return_value
        response.status_code = 302
        response.headers = {"Location": "https://cdn.example/asset"}
        with patch.object(socket, "getaddrinfo", side_effect=[
            [(0, 0, 0, "", ("8.8.8.8", 443))], socket.gaierror()
        ]):
            with self.assertRaises(ValueError):
                net._bounded_requests_open("https://media.example/asset", session=session,
                                           allow_redirects=True, validate_ssrf=True)
        self.assertEqual(session.request.call_count, 1)
        response.close.assert_called_once()

    def test_signed_url_is_preserved(self):
        url = "https://media.example/clip%20one.bin?part=1&part=2"
        with patch.object(socket, "getaddrinfo", return_value=[(0, 0, 0, "", ("8.8.8.8", 443))]):
            self.assertEqual(net.validate_remote_url(url), url)
