def normalize_action_items(items: list[dict]) -> list[dict]:
    normalized = []

    for item in items:
        normalized.append(
            {
                "task": item.get("task", "").strip(),
                "owner": item.get("owner", "Unassigned").strip() or "Unassigned",
                "priority": item.get("priority", "medium").strip().lower() or "medium",
                "deadline": item.get("deadline", "Not specified").strip() or "Not specified",
                "category": item.get("category", "other").strip().lower() or "other",
            }
        )

    return normalized