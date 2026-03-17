import json
from pathlib import Path

from app.extractor import extract_action_items
from app.formatter import normalize_action_items

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "meeting_notes.txt"
OUTPUT_FILE = BASE_DIR / "output" / "action_plan.json"


def load_notes() -> str:
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return f.read()


def save_action_plan(action_items: list[dict]) -> None:
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(action_items, f, indent=2)


def main() -> None:
    print("Loading meeting notes...")
    notes = load_notes()

    print("Extracting action items...")
    raw_items = extract_action_items(notes)

    print("Normalizing output...")
    action_items = normalize_action_items(raw_items)

    save_action_plan(action_items)

    print("\nAction plan created successfully.\n")
    print(json.dumps(action_items, indent=2))
    print(f"\nSaved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()