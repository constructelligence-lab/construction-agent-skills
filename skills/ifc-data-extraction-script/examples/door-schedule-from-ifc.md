# Worked example: door schedule from an IFC model

*Synthetic. The model is described, not real, so the script below was not run against a file for this
example. The code uses the standard IfcOpenShell API; test it on your own model.*

## What the user said

> Door schedule from our architect's IFC (IFC4, exported from Revit). I want each door's mark, type, width,
> height, fire rating and storey, grouped by storey with counts. CSV out. Python 3.11 on Windows,
> IfcOpenShell installed.

## A good answer

```python
"""Door schedule from an IFC model: mark, type, width, height, fire rating, storey.

IFC concepts used:
- IfcDoor is the door entity. OverallWidth and OverallHeight are attributes on the door itself.
- Property sets (Psets) hold extra data. Pset_DoorCommon is the standard set and holds FireRating, but
  authoring tools fill it in differently, so missing values are reported, not guessed.
- Spatial containment: a door is contained in a storey (IfcBuildingStorey). Doors placed in walls are
  sometimes contained through the wall, so we look at both.
"""
import csv
import sys
from collections import Counter

import ifcopenshell
import ifcopenshell.util.element as element_util


def storey_of(element):
    container = element_util.get_container(element)
    if container is None:  # doors hosted in a wall: use the wall's storey
        for rel in getattr(element, "FillsVoids", []) or []:
            wall = rel.RelatingOpeningElement.VoidsElements[0].RelatingBuildingElement
            container = element_util.get_container(wall)
    return container.Name if container else None


def extract_doors(model):
    rows, missing = [], Counter()
    for door in model.by_type("IfcDoor"):
        psets = element_util.get_psets(door)
        door_type = element_util.get_type(door)
        row = {
            "mark": door.Tag or door.Name,
            "type": door_type.Name if door_type else None,
            "width_mm": door.OverallWidth,
            "height_mm": door.OverallHeight,
            "fire_rating": psets.get("Pset_DoorCommon", {}).get("FireRating"),
            "storey": storey_of(door),
        }
        for key, value in row.items():
            if value in (None, ""):
                missing[key] += 1
        rows.append(row)
    return rows, missing


def main(path, out):
    model = ifcopenshell.open(path)
    project = model.by_type("IfcProject")[0]
    print(f"schema {model.schema}, project {project.Name!r}")
    rows, missing = extract_doors(model)
    # Lengths are in the model's units: check them before trusting "mm".
    rows.sort(key=lambda r: (r["storey"] or "", r["mark"] or ""))
    with open(out, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]) if rows else ["mark"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} doors written to {out}")
    for storey, count in Counter(r["storey"] for r in rows).items():
        print(f"  {storey or '[no storey]'}: {count}")
    for key, count in missing.items():
        print(f"  missing {key}: {count} door(s)")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "doors.csv")
```

**Run:** `python door_schedule.py model.ifc doors.csv`

**What depends on how the model was built**
- Fire ratings: Revit often exports them into a custom property set rather than `Pset_DoorCommon`. If the
  summary shows many missing fire ratings, list the door's property sets and change the lookup.
- Marks: Revit's Mark usually exports to `Tag`; other tools may use `Name`.
- Units: widths and heights are in the project's length unit, which may be metres or millimetres. Check it.
- Doors in curtain walls are sometimes exported as panels, not `IfcDoor`, and will not appear.
