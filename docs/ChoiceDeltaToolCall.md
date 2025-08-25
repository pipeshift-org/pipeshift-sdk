# ChoiceDeltaToolCall


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**index** | **int** |  | 
**id** | **str** |  | 
**function** | [**ChoiceDeltaToolCallFunction**](ChoiceDeltaToolCallFunction.md) |  | 
**type** | [**AnyOf**](AnyOf.md) |  | 

## Example

```python
from pipeshift_sdk.models.choice_delta_tool_call import ChoiceDeltaToolCall

# TODO update the JSON string below
json = "{}"
# create an instance of ChoiceDeltaToolCall from a JSON string
choice_delta_tool_call_instance = ChoiceDeltaToolCall.from_json(json)
# print the JSON string representation of the object
print(ChoiceDeltaToolCall.to_json())

# convert the object into a dict
choice_delta_tool_call_dict = choice_delta_tool_call_instance.to_dict()
# create an instance of ChoiceDeltaToolCall from a dict
choice_delta_tool_call_from_dict = ChoiceDeltaToolCall.from_dict(choice_delta_tool_call_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


