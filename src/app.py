from flask import Flask, request, jsonify, abort
import os
from src.services.storage import JSONStorage
from src.services.slug import slugify, unique_slug
from src.services.auth import require_admin
from src.models.post import Post

DATA_PATH = os.environ.get("LARM_DATA_PATH", "data/posts.json")

app = Flask(__name__)
storage = JSONStorage(DATA_PATH)


@app.route("/admin/create", methods=["POST"])
@require_admin
def admin_create():
    payload = request.get_json() or {}
    title = payload.get("title")
    body = payload.get("body")
    if not title or not body:
        return jsonify({"error": "title and body required"}), 400
    # generate slug
    base = slugify(title)
    existing = {p.slug for p in storage.list_all() if p.slug}
    slug = unique_slug(base, existing)
    post_data = {
        "title": title,
        "body": body,
        "excerpt": payload.get("excerpt"),
        "featured_image": payload.get("featured_image"),
        "tags": payload.get("tags", []),
        "slug": slug,
        "status": payload.get("status", "draft"),
        "author_id": payload.get("author_id", 1),
    }
    post = storage.create_post(post_data)
    return jsonify(post.to_dict()), 201


@app.route("/admin/publish/<int:post_id>", methods=["POST"])
@require_admin
def admin_publish(post_id: int):
    post = storage.get_post_by_id(post_id)
    if not post:
        abort(404)
    updates = {"status": "published", "published_at": __import__("datetime").datetime.utcnow().isoformat()}
    updated = storage.update_post(post_id, updates)
    return jsonify(updated.to_dict())


@app.route("/admin/unpublish/<int:post_id>", methods=["POST"])
@require_admin
def admin_unpublish(post_id: int):
    post = storage.get_post_by_id(post_id)
    if not post:
        abort(404)
    updates = {"status": "draft", "published_at": None}
    updated = storage.update_post(post_id, updates)
    return jsonify(updated.to_dict())


@app.route("/posts/<slug>")
def public_post(slug: str):
    post = storage.get_post_by_slug(slug)
    if not post:
        abort(404)
    return jsonify({"title": post.title, "body": post.body, "published_at": post.published_at})


@app.route("/admin/export", methods=["GET"])
@require_admin
def admin_export():
    out = os.environ.get("LARM_EXPORT_PATH", "data/export.json")
    storage.export_posts(out)
    return jsonify({"exported_to": out})


@app.route("/admin/import", methods=["POST"])
@require_admin
def admin_import():
    payload = request.get_json() or {}
    path = payload.get("path")
    if not path or not os.path.exists(path):
        return jsonify({"error": "path missing or does not exist"}), 400
    imported = storage.import_posts(path)
    return jsonify({"imported": [p.to_dict() for p in imported]})


if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", 8000)))
