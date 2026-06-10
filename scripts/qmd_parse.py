#!/usr/bin/env python3
"""Wrapper qmd search → résultats formatés pour le workflow update-kb."""
import argparse
import json
import subprocess
import sys


def main():
    p = argparse.ArgumentParser()
    p.add_argument("query")
    p.add_argument("-c", "--collection", default="sources",
                   choices=["sources", "kb"],
                   help="Collection QMD à interroger (défaut: sources)")
    p.add_argument("-n", "--top", type=int, default=8,
                   help="Nombre de résultats à afficher (défaut: 8)")
    p.add_argument("--snippet", action="store_true",
                   help="Afficher le snippet de contexte")
    args = p.parse_args()

    result = subprocess.run(
        ["qmd", "search", "-c", args.collection, args.query, "--json"],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(result.stderr, file=sys.stderr)
        sys.exit(result.returncode)

    data = json.loads(result.stdout)
    for r in data[:args.top]:
        path = r.get("file", r.get("docid", "?"))
        path_short = path[-70:] if len(path) > 70 else path
        print(f"{r['score']:.2f} | {path_short}")
        if args.snippet and r.get("snippet"):
            snippet = r["snippet"].replace("\n", " ")[:120]
            print(f"       {snippet}")


if __name__ == "__main__":
    main()
