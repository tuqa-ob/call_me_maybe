from typing import Literal
from pydantic import BaseModel, TypeAdapter


ParameterType = Literal["string", "number", "integer", "boolean"]


class ParameterDefinition(BaseModel):
    type: ParameterType


class FunctionDefinition(BaseModel):
    name: str
    description: str
    parameters: dict[str, ParameterDefinition]
    returns: ParameterDefinition

FunctionDefinitions = TypeAdapter(list[FunctionDefinition])
