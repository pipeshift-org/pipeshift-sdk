# GPUAssociationForArtifact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**association_id** | **int** | PK of the GPU‐mode association | 
**gpu_id** | **int** | ID of the GPU type | 
**gpu_name** | **str** | Human-readable GPU name | 
**cost_per_minute_cents** | **str** |  | 
**vram** | **int** | VRAM per GPU (GB) | 
**gpu_count** | **int** | How many GPUs in this mode | 
**price_cents** | **str** |  | 
**total_vram_gb** | **int** | Computed: vram × gpu_count | 

## Example

```python
from pipeshift_sdk.models.gpu_association_for_artifact import GPUAssociationForArtifact

# TODO update the JSON string below
json = "{}"
# create an instance of GPUAssociationForArtifact from a JSON string
gpu_association_for_artifact_instance = GPUAssociationForArtifact.from_json(json)
# print the JSON string representation of the object
print(GPUAssociationForArtifact.to_json())

# convert the object into a dict
gpu_association_for_artifact_dict = gpu_association_for_artifact_instance.to_dict()
# create an instance of GPUAssociationForArtifact from a dict
gpu_association_for_artifact_from_dict = GPUAssociationForArtifact.from_dict(gpu_association_for_artifact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


