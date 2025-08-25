# ModelDeploymentMetadataInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**min_scale** | **str** | Minimum scale as a string (default: &#39;1&#39;) | [optional] [default to '1']
**max_scale** | **str** | Maximum scale as a string (default: &#39;2&#39;) | [optional] [default to '2']
**target** | **str** | Target metric as a string (default: &#39;8&#39;) | [optional] [default to '8']
**scale_down_delay** | **str** | Scale down delay (default: &#39;120s&#39;) | [optional] [default to '120s']
**stable_window** | **str** | Stable window (default: &#39;60s&#39;) | [optional] [default to '60s']
**panic_window_percentage** | **float** | Panic window percentage (default: &#39;1.0&#39;) | [optional] [default to 1.0]
**panic_threshold_percentage** | **float** | Panic threshold percentage (default: &#39;1000&#39;) | [optional] [default to 1000]
**gpu_id** | **int** | GPU ID to use for deployment | 
**pooling** | **str** | pooling strategy for embedding model (default: &#39;mean&#39;) | [optional] [default to 'mean']
**max_model_len** | **int** | Maximum model length (default: 4096) | [optional] [default to 4096]

## Example

```python
from pipeshift_sdk.models.model_deployment_metadata_input import ModelDeploymentMetadataInput

# TODO update the JSON string below
json = "{}"
# create an instance of ModelDeploymentMetadataInput from a JSON string
model_deployment_metadata_input_instance = ModelDeploymentMetadataInput.from_json(json)
# print the JSON string representation of the object
print(ModelDeploymentMetadataInput.to_json())

# convert the object into a dict
model_deployment_metadata_input_dict = model_deployment_metadata_input_instance.to_dict()
# create an instance of ModelDeploymentMetadataInput from a dict
model_deployment_metadata_input_from_dict = ModelDeploymentMetadataInput.from_dict(model_deployment_metadata_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


