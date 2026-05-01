from http.server import BaseHTTPRequestHandler
import json
from kb import add_clause
from cnf import biconditional_to_cnf


def neighbors(x, y):
    return [
        (x+1, y),
        (x-1, y),
        (x, y+1),
        (x, y-1)
    ]


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)
        data = json.loads(body)
        
        x, y = data["x"], data["y"]
        percepts = data["percepts"]
        
        neigh = neighbors(x, y)
        
        # Handle Breeze
        if "Breeze" in percepts:
            pits = [f"P_{nx}_{ny}" for nx, ny in neigh]
            clauses = biconditional_to_cnf(f"B_{x}_{y}", pits)
            for c in clauses:
                add_clause(c)
        else:
            for nx, ny in neigh:
                add_clause([f"~P_{nx}_{ny}"])
        
        # Handle Stench
        if "Stench" in percepts:
            wumpus = [f"W_{nx}_{ny}" for nx, ny in neigh]
            clauses = biconditional_to_cnf(f"S_{x}_{y}", wumpus)
            for c in clauses:
                add_clause(c)
        else:
            for nx, ny in neigh:
                add_clause([f"~W_{nx}_{ny}"])
        
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        
        response = {"status": "KB updated"}
        self.wfile.write(json.dumps(response).encode())
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
