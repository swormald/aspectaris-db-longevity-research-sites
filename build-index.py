"""Regenerate the public UUID index and bulk map snapshot from records."""
import json
from pathlib import Path
from uuid import UUID

root = Path(__file__).resolve().parent / "docs"
index = {}
sites = {}
for folder, kind in [("institutions", "institution"), ("sites", "site")]:
    for path in sorted((root / "records" / folder).glob("*.json")):
        record = json.loads(path.read_text())
        key = record["id"]
        if str(UUID(key)) != key or path.stem != key or key in index:
            raise ValueError(f"Invalid or duplicate record ID: {path}")
        index[key] = {"type": kind, "path": path.relative_to(root).as_posix()}
        if kind == "site":
            if index.get(record["institutionId"], {}).get("type") != "institution":
                raise ValueError(f"Missing institution: {path}")
            sites[key] = record

previous = json.loads((root / "sites.json").read_text()) if (root / "sites.json").exists() else []
order = dict.fromkeys([row["id"] for row in previous] + list(sites))
for path, data in [("index.json", index), ("sites.json", [sites[key] for key in order if key in sites])]:
    (root / path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
