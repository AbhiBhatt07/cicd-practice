from app import app, add


def test_add():
    assert add(2, 3) == 5


def test_home():
    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    assert res.get_json()["message"] == "Hello CI/CD!"


def test_health():
    assert app.test_client().get("/health").get_json()["status"] == "ok"

