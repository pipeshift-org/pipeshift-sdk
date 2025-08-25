# ModelDeploymentRead


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**deployment_id** | **int** |  | 
**artifact_id** | **int** |  | 
**project_id** | **int** |  | 
**deployment_name** | **str** |  | 
**deployment_type** | **str** |  | 
**created_by** | **str** |  | 
**model_type** | **str** |  | 
**deployment_status** | **str** |  | 
**created_at** | **datetime** |  | 

## Example

```python
from pipeshift_sdk.models.model_deployment_read import ModelDeploymentRead

# TODO update the JSON string below
json = "{}"
# create an instance of ModelDeploymentRead from a JSON string
model_deployment_read_instance = ModelDeploymentRead.from_json(json)
# print the JSON string representation of the object
print(ModelDeploymentRead.to_json())

# convert the object into a dict
model_deployment_read_dict = model_deployment_read_instance.to_dict()
# create an instance of ModelDeploymentRead from a dict
model_deployment_read_from_dict = ModelDeploymentRead.from_dict(model_deployment_read_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


