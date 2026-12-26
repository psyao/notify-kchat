"""Stand-in for kChat: keeps the last card in card.json, and answers 422 on /refuse."""

from http.server import BaseHTTPRequestHandler, HTTPServer


class Kchat(BaseHTTPRequestHandler):
    def answer(self, status, body):
        self.send_response(status)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.answer(200, b"up")

    def do_POST(self):
        card = self.rfile.read(int(self.headers["Content-Length"]))
        if self.path == "/refuse":
            self.answer(422, b"refused")
            return
        with open("card.json", "wb") as file:
            file.write(card)
        self.answer(200, b"ok")


HTTPServer(("127.0.0.1", 8065), Kchat).serve_forever()
