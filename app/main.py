import hashlib
import sqlite3

from flask import Flask, jsonify, request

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
    pwd = hashlib.md5(b"admin123").hexdigest()  # FAILLE VOLONTAIRE : MD5
    db.execute("INSERT INTO users (name, password) VALUES (?, ?)", ("admin", pwd))
    db.commit()
    db.close()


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
    # FAILLE VOLONTAIRE : injection SQL (concatenation)
    query = "SELECT id, name FROM users WHERE name = '" + name + "'"
    rows = db.execute(query).fetchall()
    db.close()
    return jsonify(users=[{"id": r[0], "name": r[1]} for r in rows])


if __name__ == "__main__":
    init_db()
    # FAILLE VOLONTAIRE : debug actif et ecoute sur toutes les interfaces
    app.run(host="0.0.0.0", port=5000, debug=True)
