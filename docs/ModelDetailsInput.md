# ModelDetailsInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**base_model_id** | **int** |  | 
**model_name** | **str** |  | 
**model_type** | **str** |  | 
**name_alias** | **str** |  | [optional] 
**author** | **str** |  | [optional] 

## Example

```python
from pipeshift_sdk.models.model_details_input import ModelDetailsInput

# TODO update the JSON string below
json = "{}"
# create an instance of ModelDetailsInput from a JSON string
model_details_input_instance = ModelDetailsInput.from_json(json)
# print the JSON string representation of the object
print(ModelDetailsInput.to_json())

# convert the object into a dict
model_details_input_dict = model_details_input_instance.to_dict()
# create an instance of ModelDetailsInput from a dict
model_details_input_from_dict = ModelDetailsInput.from_dict(model_details_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


