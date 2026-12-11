from flask import Flask, jsonify

app = Flask(__name__)

SITES = [{"id": 1, "name": "Lakeside 4", "tents": 2}]


@app.get("/sites")
def list_sites():
    return jsonify(SITES)
