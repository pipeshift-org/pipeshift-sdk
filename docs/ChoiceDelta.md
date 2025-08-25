# ChoiceDelta


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**content** | **str** |  | 
**role** | **str** |  | 
**tool_calls** | [**List[ChoiceDeltaToolCall]**](ChoiceDeltaToolCall.md) |  | 

## Example

```python
from pipeshift_sdk.models.choice_delta import ChoiceDelta

# TODO update the JSON string below
json = "{}"
# create an instance of ChoiceDelta from a JSON string
choice_delta_instance = ChoiceDelta.from_json(json)
# print the JSON string representation of the object
print(ChoiceDelta.to_json())

# convert the object into a dict
choice_delta_dict = choice_delta_instance.to_dict()
# create an instance of ChoiceDelta from a dict
choice_delta_from_dict = ChoiceDelta.from_dict(choice_delta_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


