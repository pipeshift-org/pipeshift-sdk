# ArtifactCreateResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**artifact_id** | **int** |  | 
**artifact_name** | **str** |  | 
**artifact_type** | **str** |  | 
**created_at** | **datetime** |  | 
**presigned_url** | **str** |  | 

## Example

```python
from pipeshift_sdk.models.artifact_create_response import ArtifactCreateResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ArtifactCreateResponse from a JSON string
artifact_create_response_instance = ArtifactCreateResponse.from_json(json)
# print the JSON string representation of the object
print(ArtifactCreateResponse.to_json())

# convert the object into a dict
artifact_create_response_dict = artifact_create_response_instance.to_dict()
# create an instance of ArtifactCreateResponse from a dict
artifact_create_response_from_dict = ArtifactCreateResponse.from_dict(artifact_create_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


