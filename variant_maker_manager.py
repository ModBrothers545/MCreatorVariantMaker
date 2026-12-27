import time
import json
from pathlib import Path
from variant_maker import make_variant


def build_from_hierarchy(hierarchy_file):
    with open(hierarchy_file, "r", encoding="utf-8") as file:
        hierarchy = json.load(file)

    folder = Path(hierarchy.pop("Destination Folder"))

    for source_name, variants in hierarchy.items():
        source_path = folder / source_name

        for entry in variants:
            for dest_name, rule_path in entry.items():
                dest_path = folder / dest_name
                make_variant(source_path, rule_path, dest_path)

if __name__ == "__main__":
    try:
        while True:
            build_from_hierarchy("hierarchy.json")
            time.sleep(5)
    except KeyboardInterrupt:
        print("\nStopped.")
