# TaskMetadataCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**task_type** | **str** |  | 
**dataset_name** | **str** | The name of the dataset to be used. | 
**artifact_name** | **str** | The name of the artifact to be created. | 
**model_details** | [**ModelDetailsInput**](ModelDetailsInput.md) | Details of the model used for the task. | 
**gpu_id** | **int** | The ID of the GPU to use | 
**hyperparameters** | [**Hyperparameters**](Hyperparameters.md) |  | 

## Example

```python
from pipeshift_sdk.models.task_metadata_create import TaskMetadataCreate

# TODO update the JSON string below
json = "{}"
# create an instance of TaskMetadataCreate from a JSON string
task_metadata_create_instance = TaskMetadataCreate.from_json(json)
# print the JSON string representation of the object
print(TaskMetadataCreate.to_json())

# convert the object into a dict
task_metadata_create_dict = task_metadata_create_instance.to_dict()
# create an instance of TaskMetadataCreate from a dict
task_metadata_create_from_dict = TaskMetadataCreate.from_dict(task_metadata_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


