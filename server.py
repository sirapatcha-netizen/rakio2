import functools
import http.server
import socketserver
import threading
import webbrowser
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
PORT = 8050


def main():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(FOLDER))
    with socketserver.TCPServer(("127.0.0.1", PORT), handler) as httpd:
        url = f"http://127.0.0.1:{PORT}/index.html"
        print(f"เปิดเว็บเกมที่: {url}")
        print("กด Ctrl + C ใน Terminal เพื่อปิดเซิร์ฟเวอร์")
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nปิดเซิร์ฟเวอร์เรียบร้อย")


if __name__ == "__main__":
    main()
