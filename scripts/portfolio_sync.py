#!/usr/bin/env python3
"""Deterministic, no-fake-commit portfolio & Figma drift checker.

Runs with Python stdlib only. Uses FIGMA_ACCESS_TOKEN (optional) and
GH_TOKEN / GITHUB_TOKEN (optional) from environment variables.
Never prints or writes secret values.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


def fetch_json(url: str, headers: dict[str, str]) -> dict[str, Any]:
    req = urllib.request.Request(url, headers=headers, method="GET")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def check_figma_file(file_key: str, token: str) -> dict[str, Any]:
    url = f"https://api.figma.com/v1/files/{file_key}?depth=1"
    data = fetch_json(url, {"X-Figma-Token": token})
    pages = data.get("document", {}).get("children", [])
    return {
        "file_key": file_key,
        "name": data.get("name"),
        "version": data.get("version"),
        "last_modified": data.get("lastModified"),
        "page_count": len(pages),
        "state_hash": hashlib.sha256(
            f"{data.get('version')}:{data.get('lastModified')}:{len(pages)}".encode("utf-8")
        ).hexdigest(),
    }


def load_state(state_path: Path) -> dict[str, Any]:
    if not state_path.exists():
        return {}
    return json.loads(state_path.read_text(encoding="utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Check Figma & GitHub portfolio drift.")
    parser.add_argument("--manifest", default="portfolio-manifest.json")
    parser.add_argument("--state", default=".portfolio-sync-state.json")
    parser.add_argument("--write-state", action="store_true")
    args = parser.parse_args()

    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    state_path = Path(args.state)
    prev_state = load_state(state_path)
    next_state: dict[str, Any] = dict(prev_state)
    figma_token = os.environ.get("FIGMA_ACCESS_TOKEN", "").strip()

    report: dict[str, Any] = {
        "has_meaningful_changes": False,
        "figma_checks": [],
        "skipped_reasons": [],
    }

    for repo in manifest.get("repositories", []):
        figma = repo.get("figma")
        if not figma:
            continue
        file_key = figma["file_key"]
        if not figma_token:
            report["skipped_reasons"].append(
                f"{repo['name']}: FIGMA_ACCESS_TOKEN not set in environment; skipping live Figma API diff."
            )
            continue
        try:
            current = check_figma_file(file_key, figma_token)
            prev_hash = prev_state.get("figma", {}).get(file_key, {}).get("state_hash")
            changed = prev_hash != current["state_hash"]
            if changed:
                report["has_meaningful_changes"] = True
            report["figma_checks"].append(
                {
                    "repo": repo["name"],
                    "file_key": file_key,
                    "changed": changed,
                    "version": current["version"],
                    "last_modified": current["last_modified"],
                    "page_count": current["page_count"],
                }
            )
            next_state.setdefault("figma", {})[file_key] = current
        except urllib.error.HTTPError as exc:
            report["skipped_reasons"].append(
                f"{repo['name']}: Figma API returned HTTP {exc.code}."
            )
        except urllib.error.URLError as exc:
            report["skipped_reasons"].append(
                f"{repo['name']}: Network error contacting Figma API ({exc.reason})."
            )

    if args.write_state and report["has_meaningful_changes"]:
        state_path.write_text(json.dumps(next_state, indent=2) + "\n", encoding="utf-8")

    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
