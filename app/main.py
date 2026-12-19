import os
import sqlite3

from flask import Flask, jsonify, request
from werkzeug.security import generate_password_hash

app = Flask(__name__)
DB = "demo.db"


def get_db():
    return sqlite3.connect(DB)


def init_db():
    db = get_db()
    db.execute(
        "CREATE TABLE IF NOT EXISTS users "
        "(id INTEGER PRIMARY KEY, name TEXT, password TEXT)"
    )
    db.execute("DELETE FROM users")
    secret = os.environ.get("ADMIN_PASSWORD", "change-me")
    pwd = generate_password_hash(secret)
    db.execute("INSERT INTO users (name, password) VALUES (?, ?)", ("admin", pwd))
    db.commit()
    db.close()


@app.after_request
def add_security_headers(response):
    response.headers["Content-Security-Policy"] = "default-src 'none'"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Permissions-Policy"] = "geolocation=(), camera=()"
    response.headers["Cache-Control"] = "no-store"
    response.headers["Server"] = "webserver"
    return response


@app.route("/")
def index():
    return jsonify(message="Bienvenue sur la demo DevSecOps")


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/user")
def user():
    name = request.args.get("name", "")
    db = get_db()
    rows = db.execute(
        "SELECT id, name FROM users WHERE name = ?", (name,)
    ).fetchall()
    db.close()
    return jsonify(users=[{"id": r[0], "name": r[1]} for r in rows])


def vieux_hash(mot_de_passe):
    import hashlib
    return hashlib.md5(mot_de_passe.encode()).hexdigest()


if __name__ == "__main__":
    init_db()
    host = os.environ.get("APP_HOST", "127.0.0.1")
    app.run(host=host, port=5000)
