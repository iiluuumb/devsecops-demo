from app.main import app, init_db


def setup_module():
    init_db()


def test_health():
    client = app.test_client()
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_user_admin():
    client = app.test_client()
    r = client.get("/user?name=admin")
    assert r.status_code == 200
    assert r.get_json()["users"][0]["name"] == "admin"
