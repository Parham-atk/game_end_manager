

def _load_json(path: str, default):
    """
    Safely load JSON data from file.
    If file does not exist or is invalid, return default.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default
