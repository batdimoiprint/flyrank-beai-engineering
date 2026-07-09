import json
from http.server import BaseHTTPRequestHandler, HTTPServer
import time

class SimpleJSONHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Endpoint 1: Root status check
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            response = {
                "status": "success",
                "message": "Welcome to the smallest backend!"
            }
            self.wfile.write(json.dumps(response).encode('utf-8'))
        
        # Endpoint 2: Server time check
        elif self.path == '/time':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            response = {
                "epoch_time": time.time(),
                "readable_time": time.ctime()
            }
            self.wfile.write(json.dumps(response).encode('utf-8'))
        
        # 404 handler
        else:
            self.send_response(404)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            response = {
                "error": "Not Found",
                "path": self.path
            }
            self.wfile.write(json.dumps(response).encode('utf-8'))

def run(port=8000):
    server_address = ('', port)
    httpd = HTTPServer(server_address, SimpleJSONHandler)
    print(f"Starting server on port {port}...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        httpd.server_close()

if __name__ == '__main__':
    run()
