# ModelDeploymentArtifact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**artifact_id** | **int** |  | 
**deployment_name** | **str** |  | [optional] 
**deployment_type** | **str** |  | [optional] 
**custom_metadata** | [**ModelDeploymentMetadataInput**](ModelDeploymentMetadataInput.md) |  | 

## Example

```python
from pipeshift_sdk.models.model_deployment_artifact import ModelDeploymentArtifact

# TODO update the JSON string below
json = "{}"
# create an instance of ModelDeploymentArtifact from a JSON string
model_deployment_artifact_instance = ModelDeploymentArtifact.from_json(json)
# print the JSON string representation of the object
print(ModelDeploymentArtifact.to_json())

# convert the object into a dict
model_deployment_artifact_dict = model_deployment_artifact_instance.to_dict()
# create an instance of ModelDeploymentArtifact from a dict
model_deployment_artifact_from_dict = ModelDeploymentArtifact.from_dict(model_deployment_artifact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


