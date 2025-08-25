# FunctionDefinition


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**description** | **str** |  | [optional] 
**parameters** | **object** |  | [optional] 
**strict** | **bool** |  | [optional] 

## Example

```python
from pipeshift_sdk.models.function_definition import FunctionDefinition

# TODO update the JSON string below
json = "{}"
# create an instance of FunctionDefinition from a JSON string
function_definition_instance = FunctionDefinition.from_json(json)
# print the JSON string representation of the object
print(FunctionDefinition.to_json())

# convert the object into a dict
function_definition_dict = function_definition_instance.to_dict()
# create an instance of FunctionDefinition from a dict
function_definition_from_dict = FunctionDefinition.from_dict(function_definition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


