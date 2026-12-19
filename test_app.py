from app import app


def test_index_route_returns_200():
    app.config["TESTING"] = True
    with app.test_client() as client:
        response = client.get("/")
        assert response.status_code == 200
        assert b"HostelHub" in response.data