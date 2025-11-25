# larm-cms (minimal prototype)

Quick start (dev):

1. Create a virtualenv and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the app:

```bash
./start.sh
```

Admin endpoints (use `X-Admin-Token: devtoken` header by default):

- `POST /admin/create` JSON {title, body, ...}
- `POST /admin/publish/<id>` publish a post
- `GET /posts/<slug>` public view

Export/import CLI:

```bash
python3 -m src.cli.export_import export --out data/export.json
python3 -m src.cli.export_import import --in data/export.json
```
