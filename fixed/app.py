import subprocess
import sqlite3
import yaml
import os
from flask import Flask, request, abort

app = Flask(__name__)

API_KEY = os.environ.get("API_KEY")  # secret lu depuis l'environnement

@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    if not host.replace(".", "").isalnum():
        abort(400)
    return subprocess.check_output(["ping", "-c", "1", host])  # pas de shell

@app.route("/user")
def user():
    name = request.args.get("name", "")
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE name = ?", (name,))  # requête paramétrée
    return str(cur.fetchall())

@app.route("/config", methods=["POST"])
def config():
    data = yaml.safe_load(request.data)  # SafeLoader
    return str(data)

@app.route("/exec")
def run():
    return "ok"  # fonction supprimée

if __name__ == "__main__":
    app.run(debug=False)
