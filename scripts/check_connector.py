"""Verify the published package offline, optionally checking a matching rd-api manifest."""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "plugins/deaglo-ai"
ENDPOINT = "https://api.deaglo.com/mcp/analysis"
TOOL = re.compile(
    r"^- `(\w+)` .+ Read-only\. (Any signed-in user|CLIENT_VIEW|PROVIDER)\.$", re.M
)
REFERENCE = re.compile(
    r"\b(?:whoami|(?:market|my|excel|analytics|strategy|hedge|prepare|commit|import|simulation)_\w+)\b"
)


def check(routes=None):
    config = json.loads((PACKAGE / ".mcp.json").read_text())
    if config != {"deaglo-ai": {"type": "http", "url": ENDPOINT}}:
        raise SystemExit(
            "The public package must use only the read-only analysis endpoint."
        )
    manifest = json.loads((PACKAGE / ".claude-plugin/plugin.json").read_text())
    marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    (entry,) = marketplace["plugins"]
    if entry["name"] != manifest["name"] or entry["source"] != "./plugins/deaglo-ai":
        raise SystemExit("Marketplace plugin registration differs from the package.")
    version = manifest["version"]
    if version != entry["version"] or version != marketplace["metadata"]["version"]:
        raise SystemExit("Plugin and marketplace versions differ.")

    inventory = None
    for directory in (ROOT, PACKAGE):
        doc = (directory / "README.md").read_text()
        rows = TOOL.findall(doc)
        tools = {
            name: "ANY" if tier == "Any signed-in user" else tier for name, tier in rows
        }
        if (
            len(rows) != 26
            or len(tools) != len(rows)
            or (inventory and tools != inventory)
        ):
            raise SystemExit(
                f"Check the documented inventory and permission levels in {directory}"
            )
        if f"Version {version} connects to `{ENDPOINT}`" not in doc:
            raise SystemExit(f"Check version and endpoint in {directory}")
        inventory = tools

    for path in PACKAGE.rglob("*.md"):
        if path.name == "README.md":
            continue
        missing = set(REFERENCE.findall(path.read_text())) - inventory.keys()
        if missing:
            raise SystemExit(
                f"{path.name} references unavailable tools {sorted(missing)}"
            )

    if routes:
        rows = json.loads(routes.read_text())["routes"]
        published = {
            row["name"]: row["min_level"]
            for row in rows
            if "mcp:analysis" in row["surfaces"] and not row.get("resource_uri")
        }
        if published != inventory:
            raise SystemExit(
                f"API and plugin differ {sorted(published.items() ^ inventory.items())}"
            )
    print(f"Deaglo AI {version} · {len(inventory)} documented tools · {ENDPOINT}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--routes", type=Path, help="Candidate rd-routes/docs/routes.json"
    )
    check(parser.parse_args().routes)
