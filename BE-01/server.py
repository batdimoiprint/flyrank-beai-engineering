from http.server import HTTPServer, BaseHTTPRequestHandler
import json, time

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200 if self.path in ('/', '/time') else 404)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        res = {"msg": "Welcome"} if self.path == "/" else {"time": time.ctime()} if self.path == "/time" else {"err": "Not Found"}
        self.wfile.write(json.dumps(res).encode())

if __name__ == '__main__':
    HTTPServer(('', 8000), H).serve_forever()
