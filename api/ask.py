from http.server import BaseHTTPRequestHandler
import json
from kb import get_kb
from resolution import resolution


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)
        data = json.loads(body)
        
        x, y = data["x"], data["y"]
        
        kb = get_kb()
        
        # Check if pit is provable
        pit_true, steps1 = resolution(kb, f"P_{x}_{y}")
        
        # Check if wumpus is provable
        w_true, steps2 = resolution(kb, f"W_{x}_{y}")
        
        is_safe = not pit_true and not w_true
        
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        
        response = {
            "safe": is_safe,
            "pit_possible": pit_true,
            "wumpus_possible": w_true,
            "steps": steps1 + steps2
        }
        self.wfile.write(json.dumps(response).encode())
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
