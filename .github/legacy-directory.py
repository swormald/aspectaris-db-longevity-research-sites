import json
from pathlib import Path

root = Path("_site")
sites = json.loads((root / "data/sites.json").read_text())
records = {}
for row in sites:
    site = dict(row)
    institution = dict(id=site["institutionId"], name=site.pop("institutionName"))
    records[f"records/sites/{site['id']}.json"] = ("site", site)
    records[f"records/institutions/{institution['id']}.json"] = ("institution", institution)
index = {}
for path, (kind, record) in records.items():
    file = root / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps(record, ensure_ascii=False) + "\n")
    index[record["id"]] = {"type": kind, "path": path}
(root / "index.json").write_text(json.dumps(index, ensure_ascii=False) + "\n")
