import json
from pathlib import Path

info = "Preserve clamping for existing truncated normal parameters"


def migrate(path: Path) -> None:
    for index_file in path.glob("experiments/*/index.json"):
        index = json.loads(index_file.read_text(encoding="utf-8"))
        changed = False
        for parameter in index.get("experiment", {}).get("parameter_configuration", []):
            if parameter["type"] == "gen_kw":
                distribution = parameter["distribution"]
                if distribution["name"] == "truncated_normal":
                    distribution["name"] = "clamped_normal"
                    changed = True
        if changed:
            index_file.write_text(json.dumps(index, indent=2), encoding="utf-8")
