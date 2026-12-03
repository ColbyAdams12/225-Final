from main import app


def test_home():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Colby Adams' CIT 225 Final Project" in response.data


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "healthy"}


def test_invalid_page():
    client = app.test_client()
    response = client.get("/invalid")

    assert response.status_code == 404
