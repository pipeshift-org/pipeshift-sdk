# ModelInfoRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | **str** |  | 

## Example

```python
from pipeshift_sdk.models.model_info_request import ModelInfoRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ModelInfoRequest from a JSON string
model_info_request_instance = ModelInfoRequest.from_json(json)
# print the JSON string representation of the object
print(ModelInfoRequest.to_json())

# convert the object into a dict
model_info_request_dict = model_info_request_instance.to_dict()
# create an instance of ModelInfoRequest from a dict
model_info_request_from_dict = ModelInfoRequest.from_dict(model_info_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


