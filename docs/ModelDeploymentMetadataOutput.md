# ModelDeploymentMetadataOutput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**min_scale** | **str** | Minimum scale as a string (default: &#39;1&#39;) | [default to '1']
**max_scale** | **str** | Maximum scale as a string (default: &#39;2&#39;) | [default to '2']
**target** | **str** | Target metric as a string (default: &#39;8&#39;) | [default to '8']
**scale_down_delay** | **str** | Scale down delay (default: &#39;120s&#39;) | [default to '120s']
**stable_window** | **str** | Stable window (default: &#39;60s&#39;) | [default to '60s']
**panic_window_percentage** | **float** | Panic window percentage (default: &#39;1.0&#39;) | [default to 1.0]
**panic_threshold_percentage** | **float** | Panic threshold percentage (default: &#39;1000&#39;) | [default to 1000]
**gpu_id** | **int** | GPU ID to use for deployment | 
**pooling** | **str** | pooling strategy for embedding model (default: &#39;mean&#39;) | [default to 'mean']
**max_model_len** | **int** | Maximum model length (default: 4096) | [default to 4096]

## Example

```python
from pipeshift_sdk.models.model_deployment_metadata_output import ModelDeploymentMetadataOutput

# TODO update the JSON string below
json = "{}"
# create an instance of ModelDeploymentMetadataOutput from a JSON string
model_deployment_metadata_output_instance = ModelDeploymentMetadataOutput.from_json(json)
# print the JSON string representation of the object
print(ModelDeploymentMetadataOutput.to_json())

# convert the object into a dict
model_deployment_metadata_output_dict = model_deployment_metadata_output_instance.to_dict()
# create an instance of ModelDeploymentMetadataOutput from a dict
model_deployment_metadata_output_from_dict = ModelDeploymentMetadataOutput.from_dict(model_deployment_metadata_output_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


