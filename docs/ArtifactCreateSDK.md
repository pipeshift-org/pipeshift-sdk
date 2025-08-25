# ArtifactCreateSDK


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**artifact_name** | **str** |  | 
**artifact_id** | **int** |  | 
**artifact_type** | **str** |  | 

## Example

```python
from pipeshift_sdk.models.artifact_create_sdk import ArtifactCreateSDK

# TODO update the JSON string below
json = "{}"
# create an instance of ArtifactCreateSDK from a JSON string
artifact_create_sdk_instance = ArtifactCreateSDK.from_json(json)
# print the JSON string representation of the object
print(ArtifactCreateSDK.to_json())

# convert the object into a dict
artifact_create_sdk_dict = artifact_create_sdk_instance.to_dict()
# create an instance of ArtifactCreateSDK from a dict
artifact_create_sdk_from_dict = ArtifactCreateSDK.from_dict(artifact_create_sdk_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


