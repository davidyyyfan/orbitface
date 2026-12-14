"""Command-line interface for OrbitFace (`orbitface list|search|pull|entropy`)."""

import argparse
import json
import sys
from .client import OrbitalHub


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="orbitface",
        description="OrbitFace CLI — Hugging Face in Space (Maximize the Light Cone)",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # list
    p_list = subparsers.add_parser("list", help="List curated Space AI payloads")
    p_list.add_argument("--type", choices=["model", "dataset", "space"], default=None)

    # search
    p_search = subparsers.add_parser("search", help="Search payloads by keyword")
    p_search.add_argument("query", type=str, help="Keyword (e.g. nasa, vision, mars)")

    # pull
    p_pull = subparsers.add_parser("pull", help="Git clone a curated Space AI repo")
    p_pull.add_argument("repo", type=str, help="Repo name or keyword (e.g. fprime)")

    # entropy
    subparsers.add_parser("entropy", help="Sample a simulated PoSC cosmic radiation seed")

    args = parser.parse_args()
    hub = OrbitalHub()

    if args.command == "list":
        items = hub.list_payloads(args.type)
        print(f"\n🛰️  ORBITFACE CATALOG ({len(items)} payloads)\n" + "=" * 60)
        for item in items:
            print(f"[{item['type'].upper():7}] {item['org']} / {item['name']}")
            print(f"          Task: {item['task']} | GitHub: {item['github']}\n")

    elif args.command == "search":
        items = hub.search(args.query)
        print(f"\n🔎 SEARCH RESULTS FOR '{args.query}' ({len(items)} found)\n" + "=" * 60)
        for item in items:
            print(f"- {item['org']}/{item['name']}: {item['summary']}")
            print(f"  Install: {item['install']}\n")

    elif args.command == "pull":
        ok = hub.pull(args.repo)
        sys.exit(0 if ok else 1)

    elif args.command == "entropy":
        print(json.dumps(hub.get_cosmic_entropy(), indent=2))


if __name__ == "__main__":
    main()
