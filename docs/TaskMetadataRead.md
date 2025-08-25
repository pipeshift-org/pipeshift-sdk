# TaskMetadataRead


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**task_type** | **str** |  | 
**dataset_name** | **str** | The name of the dataset to be used. | 
**artifact_name** | **str** | The name of the artifact to be created. | 
**model_details** | [**ModelDetailsOutput**](ModelDetailsOutput.md) | Details of the model used for the task. | 
**gpu_id** | **int** | The ID of the GPU to use | 
**hyperparameters** | [**Hyperparameters1**](Hyperparameters1.md) |  | 
**eta** | **str** |  | 
**creator** | [**Creator**](Creator.md) | Creator of the task. | 

## Example

```python
from pipeshift_sdk.models.task_metadata_read import TaskMetadataRead

# TODO update the JSON string below
json = "{}"
# create an instance of TaskMetadataRead from a JSON string
task_metadata_read_instance = TaskMetadataRead.from_json(json)
# print the JSON string representation of the object
print(TaskMetadataRead.to_json())

# convert the object into a dict
task_metadata_read_dict = task_metadata_read_instance.to_dict()
# create an instance of TaskMetadataRead from a dict
task_metadata_read_from_dict = TaskMetadataRead.from_dict(task_metadata_read_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


