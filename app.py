# Simple Calculator Application
# Author: cyberfreek

from http.server import HTTPServer, BaseHTTPRequestHandler

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

class AppHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        output = (
            "Welcome, cyberfreek! Simple Python Calculator (Dockerized)\n"
            f"Addition (10 + 5): {add(10, 5)}\n"
            f"Subtraction (10 - 5): {subtract(10, 5)}\n"
            f"Multiplication (10 * 5): {multiply(10, 5)}\n"
        )
        self.wfile.write(output.encode())

if __name__ == "__main__":
    print("Welcome, cyberfreek! Simple Python Calculator", flush=True)
    print("Addition (10 + 5):", add(10, 5), flush=True)
    print("Subtraction (10 - 5):", subtract(10, 5), flush=True)
    print("Multiplication (10 * 5):", multiply(10, 5), flush=True)
    print("Server running on port 8080...", flush=True)
    HTTPServer(("0.0.0.0", 8080), AppHandler).serve_forever()
