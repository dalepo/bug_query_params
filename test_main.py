import pytest
from fastapi.testclient import TestClient
from main import app
from models import ModelA, ModelB


client = TestClient(app)


class TestQueryEndpoint:
    """Tests for the /query endpoint with discriminated union query parameters."""

    def test_root_endpoint(self):
        """Test that the root endpoint is accessible."""
        response = client.get("/")
        assert response.status_code == 200
        assert "message" in response.json()

    def test_query_with_model_a(self):
        """Test GET /query with ModelA parameters."""
        response = client.get("/query?type=a&value_a=hello&count=5")
        assert response.status_code == 200

        data = response.json()
        assert data["model_type"] == "ModelA"
        assert data["received_model"]["type"] == "a"
        assert data["received_model"]["value_a"] == "hello"
        assert data["received_model"]["count"] == 5

    def test_query_with_model_b(self):
        """Test GET /query with ModelB parameters."""
        response = client.get("/query?type=b&value_b=world&score=3.14")
        assert response.status_code == 200

        data = response.json()
        assert data["model_type"] == "ModelB"
        assert data["received_model"]["type"] == "b"
        assert data["received_model"]["value_b"] == "world"
        assert data["received_model"]["score"] == 3.14

    def test_post_query_with_model_a(self):
        """Test POST /query with ModelA parameters."""
        response = client.post(
            "/query", json={"type": "a", "value_a": "hello", "count": 5}
        )
        assert response.status_code == 200

        data = response.json()
        assert data["model_type"] == "ModelA"
        assert data["received_model"]["type"] == "a"
        assert data["received_model"]["value_a"] == "hello"
        assert data["received_model"]["count"] == 5

    def test_post_query_with_model_b(self):
        """Test POST /query with ModelB parameters."""
        response = client.post(
            "/query", json={"type": "b", "value_b": "world", "score": 3.14}
        )
        assert response.status_code == 200

        data = response.json()
        assert data["model_type"] == "ModelB"
        assert data["received_model"]["type"] == "b"
        assert data["received_model"]["value_b"] == "world"
        assert data["received_model"]["score"] == 3.14


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
