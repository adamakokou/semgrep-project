import os
import sqlite3
import subprocess
import yaml
from flask import Flask, request

app = Flask(__name__)

API_KEY = "sk-1234567890abcdef"  # secret en dur

@app.route("/ping")
def ping():
    host = request.args.get("host")
    return subprocess.check_output("ping -c 1 " + host, shell=True)  # injection de commande

@app.route("/user")
def user():
    name = request.args.get("name")
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE name = '" + name + "'")  # injection SQL
    return str(cur.fetchall())

@app.route("/config", methods=["POST"])
def config():
    data = yaml.load(request.data)  # désérialisation non sûre
    return str(data)

@app.route("/exec")
def run():
    os.system("echo " + request.args.get("cmd", ""))  # os.system avec entrée utilisateur
    return "ok"

if __name__ == "__main__":
    app.run(debug=True)  # debug activé
