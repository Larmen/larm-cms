import json
import os
from threading import Lock
from typing import Optional, List, Dict, Any

from src.models.post import Post


class JSONStorage:
    def __init__(self, path: str):
        self.path = path
        self._lock = Lock()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if not os.path.exists(self.path):
            with open(self.path, "w") as f:
                json.dump({"posts": [], "next_id": 1}, f)

    def _read(self) -> Dict[str, Any]:
        with open(self.path, "r") as f:
            return json.load(f)

    def _write(self, data: Dict[str, Any]):
        with open(self.path, "w") as f:
            json.dump(data, f, indent=2)

    def create_post(self, data: Dict[str, Any]) -> Post:
        with self._lock:
            store = self._read()
            post_id = store.get("next_id", 1)
            data["id"] = post_id
            store_posts = store.setdefault("posts", [])
            store_posts.append(data)
            store["next_id"] = post_id + 1
            self._write(store)
            return Post(**data)

    def update_post(self, post_id: int, updates: Dict[str, Any]) -> Optional[Post]:
        with self._lock:
            store = self._read()
            for i, p in enumerate(store.get("posts", [])):
                if p.get("id") == post_id:
                    p.update(updates)
                    p["updated_at"] = __import__("datetime").datetime.utcnow().isoformat()
                    store["posts"][i] = p
                    self._write(store)
                    return Post(**p)
        return None

    def get_post_by_id(self, post_id: int) -> Optional[Post]:
        store = self._read()
        for p in store.get("posts", []):
            if p.get("id") == post_id:
                return Post(**p)
        return None

    def get_post_by_slug(self, slug: str) -> Optional[Post]:
        store = self._read()
        for p in store.get("posts", []):
            if p.get("slug") == slug and p.get("status") == "published":
                return Post(**p)
        return None

    def list_published(self) -> List[Post]:
        store = self._read()
        return [Post(**p) for p in store.get("posts", []) if p.get("status") == "published"]

    def list_all(self) -> List[Post]:
        store = self._read()
        return [Post(**p) for p in store.get("posts", [])]

    def delete_post(self, post_id: int) -> bool:
        with self._lock:
            store = self._read()
            posts = store.get("posts", [])
            new_posts = [p for p in posts if p.get("id") != post_id]
            if len(new_posts) == len(posts):
                return False
            store["posts"] = new_posts
            self._write(store)
            return True

    def export_posts(self, out_path: str, post_ids: Optional[List[int]] = None) -> str:
        store = self._read()
        posts = store.get("posts", [])
        if post_ids is not None:
            posts = [p for p in posts if p.get("id") in post_ids]
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w") as f:
            json.dump({"exported_at": __import__("datetime").datetime.utcnow().isoformat(), "posts": posts}, f, indent=2)
        return out_path

    def import_posts(self, in_path: str) -> List[Post]:
        with open(in_path, "r") as f:
            payload = json.load(f)
        imported = []
        for p in payload.get("posts", []):
            # avoid reusing id from other system: assign new id
            p_copy = dict(p)
            p_copy.pop("id", None)
            # basic normalization
            created = self.create_post(p_copy)
            imported.append(created)
        return imported
