# ModelDeploymentApiRead


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**artifact_id** | **int** |  | 
**artifact_type** | **str** |  | 
**artifact_name** | **str** |  | 
**name_alias** | **str** |  | 
**author** | **str** |  | 
**artifact_category** | **str** |  | 
**developer_id** | **str** |  | 
**base_model_name** | **str** |  | 
**modality** | **List[str]** |  | 
**model_deployments** | [**List[DeploymentDetail]**](DeploymentDetail.md) |  | 

## Example

```python
from pipeshift_sdk.models.model_deployment_api_read import ModelDeploymentApiRead

# TODO update the JSON string below
json = "{}"
# create an instance of ModelDeploymentApiRead from a JSON string
model_deployment_api_read_instance = ModelDeploymentApiRead.from_json(json)
# print the JSON string representation of the object
print(ModelDeploymentApiRead.to_json())

# convert the object into a dict
model_deployment_api_read_dict = model_deployment_api_read_instance.to_dict()
# create an instance of ModelDeploymentApiRead from a dict
model_deployment_api_read_from_dict = ModelDeploymentApiRead.from_dict(model_deployment_api_read_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


