from src.pipeline import load_definitions
from src.schemas import FunctionDefinition, FunctionDefinitions

definitions = load_definitions("data/input/functions_definition.json")

for definition in definitions:
    function = FunctionDefinition.model_validate(definition)
    print(function)
    print(type(function))


##TypeAdapter usage
functions = FunctionDefinitions.validate_python(definitions)
print(functions)
print(type(functions))
