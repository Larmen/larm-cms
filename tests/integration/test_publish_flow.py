import os
import tempfile
import json
import pytest

from src.app import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    data_file = tmp_path / "posts.json"
    data_file.write_text(json.dumps({"posts": [], "next_id": 1}))
    monkeypatch.setenv("LARM_DATA_PATH", str(data_file))
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_create_publish_and_view(client):
    # create (requires admin token)
    resp = client.post(
        "/admin/create",
        json={"title": "Hello World", "body": "This is the first post"},
        headers={"X-Admin-Token": "devtoken"},
    )
    assert resp.status_code == 201
    post = resp.get_json()
    post_id = post["id"]

    # publish
    resp2 = client.post(f"/admin/publish/{post_id}", headers={"X-Admin-Token": "devtoken"})
    assert resp2.status_code == 200
    published = resp2.get_json()
    assert published["status"] == "published"

    # view public
    slug = published["slug"]
    resp3 = client.get(f"/posts/{slug}")
    assert resp3.status_code == 200
    body = resp3.get_json()
    assert body["title"] == "Hello World"
    assert "This is the first post" in body["body"]
