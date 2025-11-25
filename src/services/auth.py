import os
from functools import wraps
from flask import request, abort


def _admin_token() -> str:
    return os.environ.get("LARM_ADMIN_TOKEN", "devtoken")


def require_admin(f):
    @wraps(f)
    def wrapped(*args, **kwargs):
        token = request.headers.get("X-Admin-Token") or request.args.get("token")
        if token != _admin_token():
            abort(401)
        return f(*args, **kwargs)

    return wrapped
