import json


def load_definitions(path: str) -> list[dict]:
    try:
        with open(path, "r") as file:
            definitions = json.load(file)
    except FileNotFoundError:
        raise ValueError(f"File not found: {path}")
    except json.JSONDecodeError:
        raise ValueError(f"Invalid JSON file: {path}")

    return definitions
