# DeploymentDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**deployment_id** | **int** |  | 
**deployment_name** | **str** |  | 
**deployment_status** | **str** |  | 
**deployment_type** | **str** |  | 
**created_at** | **datetime** |  | 
**created_by** | **str** |  | 
**custom_metadata** | [**ModelDeploymentMetadataOutput**](ModelDeploymentMetadataOutput.md) |  | 

## Example

```python
from pipeshift_sdk.models.deployment_detail import DeploymentDetail

# TODO update the JSON string below
json = "{}"
# create an instance of DeploymentDetail from a JSON string
deployment_detail_instance = DeploymentDetail.from_json(json)
# print the JSON string representation of the object
print(DeploymentDetail.to_json())

# convert the object into a dict
deployment_detail_dict = deployment_detail_instance.to_dict()
# create an instance of DeploymentDetail from a dict
deployment_detail_from_dict = DeploymentDetail.from_dict(deployment_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


