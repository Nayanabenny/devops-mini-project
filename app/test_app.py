from app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_home():
    res = client().get("/")
    assert res.status_code == 200
    assert "Hello" in res.get_json()["message"]


def test_tasks():
    res = client().get("/tasks")
    assert res.status_code == 200
    assert res.get_json()["count"] == 4


def test_health():
    res = client().get("/health")
    assert res.get_json() == {"status": "UP"}


def test_metrics():
    c = client()
    c.get("/")
    res = c.get("/metrics")
    assert res.status_code == 200
    assert b"app_requests_total" in res.data
