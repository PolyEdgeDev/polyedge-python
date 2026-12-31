import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

from polyedge import PolyEdgeClient


class RequestURLs(unittest.TestCase):
    """The requests the REST methods send: path, and only the query parameters that were set."""

    def setUp(self):
        sent = self.sent = []

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                sent.append(self.path)
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"{}")

            def log_message(self, *args):
                pass

        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{self.server.server_port}"
        self.client = PolyEdgeClient("key", api_base_url=url, stream_base_url=url)

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def test_request_urls(self):
        c = self.client
        c.analytics.get_leaderboard()
        c.analytics.get_leaderboard(5, 10, tag="pop-culture", min_roi=-1.5, min_pnl=0)
        c.analytics.get_market("7", include_orders=True)
        c.analytics.get_trader_market_orders("0xa", "7")
        c.streams.get_session_history(stream_id="a&b")
        c.account.get_ledger()
        self.assertEqual(self.sent, [
            "/v2/analytics/leaderboard",
            "/v2/analytics/leaderboard?tag=pop-culture&limit=5&offset=10&min_roi=-1.5&min_pnl=0",
            "/v2/markets/7?include_orders=true",
            "/v2/traders/0xa/markets/7/orders",
            "/sessions/history?stream_id=a%26b",
            "/v2/user/ledger",
        ])


if __name__ == "__main__":
    unittest.main()
