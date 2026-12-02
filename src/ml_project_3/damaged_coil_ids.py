import csv
import sys
from argparse import ArgumentParser
from pathlib import Path
from typing import TypedDict


DATA_DIR = Path(__file__).resolve().parents[2] / "data"


class LabeledOverview(TypedDict):
    image_path: Path
    coil_id: str
    label: int


def jpeg_files(folder: Path) -> list[Path]:
    return sorted(
        photo
        for photo in folder.iterdir()
        if photo.suffix.lower() in {".jpg", ".jpeg"} and photo.is_file()
    )


def coil_id_from_photo(photo: Path) -> str:
    # The filename ends with _<coil ID>_<timestamp>_<photo number>.jpg.
    fields = photo.stem.split("_")
    if len(fields) < 3 or not fields[-3]:
        raise ValueError(f"Cannot extract a coil ID from {photo.name!r}")
    return fields[-3]


def get_damaged_coil_ids(folder: str | Path | None = None) -> set[str]:
    """Read unique coil IDs from every JPEG in BOBINAS-AVARIADAS."""
    folder = DATA_DIR / "BOBINAS-AVARIADAS" if folder is None else Path(folder)
    return {coil_id_from_photo(photo) for photo in jpeg_files(folder)}


def get_labeled_overviews(
    damaged_ids: set[str], folder: str | Path | None = None
) -> list[LabeledOverview]:
    """Label overviews using damaged IDs and AVARIA- evidence in BOBINAS."""
    folder = DATA_DIR / "BOBINAS" if folder is None else Path(folder)
    photos = jpeg_files(folder)
    evidence_ids = {coil_id_from_photo(photo) for photo in photos if photo.name.startswith("AVARIA-")}
    positive_ids = damaged_ids | evidence_ids

    examples = []
    for photo in photos:
        if not photo.name.startswith("CARGA_BB"):
            continue
        coil_id = coil_id_from_photo(photo)
        label = 1 if coil_id in positive_ids else 0
        examples.append({"image_path": photo, "coil_id": coil_id, "label": label})
    return examples


if __name__ == "__main__":
    parser = ArgumentParser(description="Read damaged coil IDs or label BOBINAS overviews.")
    parser.add_argument("--label-bobinas", action="store_true", help="Print labeled overviews as CSV.")
    args = parser.parse_args()

    damaged_ids = get_damaged_coil_ids()
    if args.label_bobinas:
        writer = csv.DictWriter(sys.stdout, fieldnames=["image_path", "coil_id", "label"])
        writer.writeheader()
        writer.writerows(get_labeled_overviews(damaged_ids))
    else:
        for coil_id in sorted(damaged_ids):
            print(coil_id)
