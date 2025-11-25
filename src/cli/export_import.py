#!/usr/bin/env python3
import argparse
import os
from src.services.storage import JSONStorage


def main():
    parser = argparse.ArgumentParser("export-import")
    sub = parser.add_subparsers(dest="cmd")
    p1 = sub.add_parser("export")
    p1.add_argument("--out", default="data/export.json")
    p2 = sub.add_parser("import")
    p2.add_argument("--in", dest="infile", required=True)

    args = parser.parse_args()
    storage = JSONStorage(os.environ.get("LARM_DATA_PATH", "data/posts.json"))
    if args.cmd == "export":
        path = storage.export_posts(args.out)
        print(f"Exported to: {path}")
    elif args.cmd == "import":
        imported = storage.import_posts(args.infile)
        print(f"Imported {len(imported)} posts")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
