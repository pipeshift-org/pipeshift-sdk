# EligibleModelDeploymentRead


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**deployment_id** | **int** |  | 
**deployment_name** | **str** |  | 

## Example

```python
from pipeshift_sdk.models.eligible_model_deployment_read import EligibleModelDeploymentRead

# TODO update the JSON string below
json = "{}"
# create an instance of EligibleModelDeploymentRead from a JSON string
eligible_model_deployment_read_instance = EligibleModelDeploymentRead.from_json(json)
# print the JSON string representation of the object
print(EligibleModelDeploymentRead.to_json())

# convert the object into a dict
eligible_model_deployment_read_dict = eligible_model_deployment_read_instance.to_dict()
# create an instance of EligibleModelDeploymentRead from a dict
eligible_model_deployment_read_from_dict = EligibleModelDeploymentRead.from_dict(eligible_model_deployment_read_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


