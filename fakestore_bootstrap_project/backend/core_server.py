import http.server
import socketserver
import requests
import json

PORT = 8001
FAKESTORE_API = "https://fakestoreapi.com/products"

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/products':
            resp = requests.get(FAKESTORE_API)
            self.send_response(200 if resp.status_code == 200 else 500)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            if resp.status_code == 200:
                self.wfile.write(json.dumps(resp.json()).encode())
            else:
                self.wfile.write(json.dumps({'error': 'Failed to fetch products'}).encode())
        else:
            super().do_GET()

if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Serving at http://localhost:{PORT}")
        httpd.serve_forever()
