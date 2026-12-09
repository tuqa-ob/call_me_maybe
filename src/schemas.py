import json
from typing import Literal
from pydantic import BaseModel


ParameterType = Literal["string", "number", "integer", "boolean"]


class ParameterDefinition(BaseModel):
    type: ParameterType


class FunctionDefinition(BaseModel):
    # الحقول هون


def load_definitions(path: str) -> list[dict]:
    try:
        with open(path, "r") as file:
            definitions = json.load(file)
    except FileNotFoundError:
        raise ValueError(f"File not found: {path}")
    except json.JSONDecodeError:
        raise ValueError(f"Invalid JSON file: {path}")

    return definitions
