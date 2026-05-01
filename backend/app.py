from flask import Flask, request, jsonify
from flask_cors import CORS

from backend.logic.kb import add_clause, get_kb, reset_kb
from backend.logic.cnf import biconditional_to_cnf
from backend.logic.resolution import resolution

app = Flask(__name__)
CORS(app)


# ---------- HELPERS ----------
def neighbors(x, y):
    return [
        (x+1, y),
        (x-1, y),
        (x, y+1),
        (x, y-1)
    ]


# ---------- RESET ----------
@app.route('/reset', methods=['POST'])
def reset():
    reset_kb()
    return jsonify({"status": "KB reset"})


# ---------- TELL ----------
@app.route('/tell', methods=['POST'])
def tell():
    data = request.json
    x, y = data["x"], data["y"]
    percepts = data["percepts"]

    neigh = neighbors(x, y)

    # ---------- BREEZE ----------
    if "Breeze" in percepts:
        pits = [f"P_{nx}_{ny}" for nx, ny in neigh]
        clauses = biconditional_to_cnf(f"B_{x}_{y}", pits)
        for c in clauses:
            add_clause(c)
    else:
        for nx, ny in neigh:
            add_clause([f"~P_{nx}_{ny}"])

    # ---------- STENCH ----------
    if "Stench" in percepts:
        wumpus = [f"W_{nx}_{ny}" for nx, ny in neigh]
        clauses = biconditional_to_cnf(f"S_{x}_{y}", wumpus)
        for c in clauses:
            add_clause(c)
    else:
        for nx, ny in neigh:
            add_clause([f"~W_{nx}_{ny}"])

    return jsonify({"status": "KB updated"})


# ---------- ASK ----------
@app.route('/ask', methods=['POST'])
def ask():
    data = request.json
    x, y = data["x"], data["y"]

    kb = get_kb()

    pit_true, steps1 = resolution(kb, f"P_{x}_{y}")
    w_true, steps2 = resolution(kb, f"W_{x}_{y}")

    is_safe = not pit_true and not w_true

    return jsonify({
        "safe": is_safe,
        "pit_possible": pit_true,
        "wumpus_possible": w_true,
        "steps": steps1 + steps2
    })


# ---------- RUN ----------
if __name__ == '__main__':
    app.run(debug=False, use_reloader=False)
