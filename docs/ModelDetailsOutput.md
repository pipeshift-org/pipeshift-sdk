# ModelDetailsOutput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**base_model_id** | **int** |  | 
**model_name** | **str** |  | 
**model_type** | **str** |  | 
**name_alias** | **str** |  | 
**author** | **str** |  | 

## Example

```python
from pipeshift_sdk.models.model_details_output import ModelDetailsOutput

# TODO update the JSON string below
json = "{}"
# create an instance of ModelDetailsOutput from a JSON string
model_details_output_instance = ModelDetailsOutput.from_json(json)
# print the JSON string representation of the object
print(ModelDetailsOutput.to_json())

# convert the object into a dict
model_details_output_dict = model_details_output_instance.to_dict()
# create an instance of ModelDetailsOutput from a dict
model_details_output_from_dict = ModelDetailsOutput.from_dict(model_details_output_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


