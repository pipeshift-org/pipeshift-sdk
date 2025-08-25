# TaskRead


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**task_id** | **int** |  | 
**task_type** | **str** |  | 
**status** | **str** |  | 
**status_log** | **str** |  | 
**created_at** | **datetime** |  | 
**task_metadata** | [**TaskMetadataRead**](TaskMetadataRead.md) |  | 
**started_at** | **datetime** |  | 
**updated_at** | **datetime** |  | 
**created_by_id** | **str** |  | 
**project_id** | **int** |  | 

## Example

```python
from pipeshift_sdk.models.task_read import TaskRead

# TODO update the JSON string below
json = "{}"
# create an instance of TaskRead from a JSON string
task_read_instance = TaskRead.from_json(json)
# print the JSON string representation of the object
print(TaskRead.to_json())

# convert the object into a dict
task_read_dict = task_read_instance.to_dict()
# create an instance of TaskRead from a dict
task_read_from_dict = TaskRead.from_dict(task_read_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


