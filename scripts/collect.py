"""Measure public default branches. Requires an authenticated GitHub CLI."""
from collections import Counter
import json
from pathlib import PurePosixPath
import subprocess

OWNER = "CircuitSage25"


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", path], text=True))


def repositories():
    page = 1
    while True:
        entries = api(f"users/{OWNER}/repos?type=owner&per_page=100&page={page}")
        for repo in entries:
            if not repo["fork"] and not repo["private"]:
                yield repo
        if len(entries) < 100:
            return
        page += 1


def collect():
    data = {}
    for repo in repositories():
        name = repo["name"]
        url = f"repos/{OWNER}/{name}"
        languages = api(f"{url}/languages")
        tree = api(f"{url}/git/trees/{repo['default_branch']}?recursive=1")
        if tree["truncated"]:
            raise ValueError(f"Truncated tree for {name}")
        sources = Counter()
        for entry in tree["tree"]:
            file = PurePosixPath(entry["path"])
            if entry["type"] != "blob" or entry["mode"] == "120000":
                continue
            if set(file.parts) & {"results", "build", "evidence", "vendor", "third_party"}:
                continue
            if not file.suffix or file.suffix in (".f", ".S", ".sdc"):
                print("SOURCE", name, file, entry["size"])
            sources[file.suffix or file.name] += entry["size"]
        data[name] = {"languages": languages, "files": dict(sources)}
    return data


if __name__ == "__main__":
    for name, stats in collect().items():
        print("MEASURE", name, json.dumps(stats, sort_keys=True))
