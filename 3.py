


def _save_json(path: str, data) -> None:
    """
    Safely save JSON data to file.
    """
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
