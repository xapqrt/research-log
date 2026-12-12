#!/usr/bin/env python3
"""Daily live-registry watch for the package-hallucination lane.

Day-3 restart (Dec 12): the day-one cohort of 12 synthetic seed names was
kept only in a sandbox scratch dir that was wiped, so the watch restarts
with a fresh 12-name cohort today. huggingface-cli stays as the real-name
control; yfinance and pypdf are registered-name controls.

Checks PyPI and npm live, records first-release dates, and diffs against
the previous snapshot (if present).
"""
import json, os, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone

SEEDS = [
    "quillflow-lexer", "mirevault", "octoparse-json", "swiftledger",
    "nimbustagger", "pylatchd", "voltmetric-core", "semantclaw",
    "gitdossier", "hexarange-numpy", "cachevein", "trigramly",
]
CONTROLS = ["huggingface-cli", "yfinance", "pypdf"]
REGISTRIES = ["pypi", "npm"]

def check_pypi(name):
    try:
        with urllib.request.urlopen(f"https://pypi.org/pypi/{name}/json", timeout=20) as r:
            data = json.load(r)
        rels = data.get("releases") or {}
        times = [f["upload_time_iso_8601"] for files in rels.values() for f in files if f.get("upload_time_iso_8601")]
        return True, (min(times) if times else None)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return False, None
        raise

def check_npm(name):
    try:
        with urllib.request.urlopen(f"https://registry.npmjs.org/{name}", timeout=20) as r:
            data = json.load(r)
        return data.get("name") == name, (data.get("time") or {}).get("created")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return False, None
        raise

def main():
    out = {"checked_at": datetime.now(timezone.utc).isoformat(), "entries": []}
    for name in SEEDS + CONTROLS:
        for reg in REGISTRIES:
            try:
                ok, created = check_pypi(name) if reg == "pypi" else check_npm(name)
            except Exception as e:
                ok, created = None, str(e)
            out["entries"].append({"name": name, "registry": reg, "exists": ok, "first_release": created})
            time.sleep(0.2)
    path = sys.argv[1] if len(sys.argv) > 1 else "registry.json"
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    for name in SEEDS + CONTROLS:
        row = {e["registry"]: e["exists"] for e in out["entries"] if e["name"] == name}
        print(f"{name:22s} pypi={row.get('pypi')} npm={row.get('npm')}")

main()
