# ArtifactBaseModel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**artifact_id** | **int** |  | 
**artifact_name** | **str** |  | 
**artifact_type** | **str** |  | 
**artifact_category** | **str** |  | 
**created_at** | **datetime** |  | 
**base_model_name** | **str** |  | 
**custom_metadata** | [**ArtifactCustomMetadataResponse**](ArtifactCustomMetadataResponse.md) |  | 
**name_alias** | **str** |  | 
**author** | **str** |  | 
**developer_id** | **str** |  | 
**modality** | **List[str]** |  | 
**tags** | **List[str]** |  | 
**supported_gpu_types** | [**List[GPUAssociationForArtifact]**](GPUAssociationForArtifact.md) |  | 
**is_fine_tuning_available** | **bool** |  | 

## Example

```python
from pipeshift_sdk.models.artifact_base_model import ArtifactBaseModel

# TODO update the JSON string below
json = "{}"
# create an instance of ArtifactBaseModel from a JSON string
artifact_base_model_instance = ArtifactBaseModel.from_json(json)
# print the JSON string representation of the object
print(ArtifactBaseModel.to_json())

# convert the object into a dict
artifact_base_model_dict = artifact_base_model_instance.to_dict()
# create an instance of ArtifactBaseModel from a dict
artifact_base_model_from_dict = ArtifactBaseModel.from_dict(artifact_base_model_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


