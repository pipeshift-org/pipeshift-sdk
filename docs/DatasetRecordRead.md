# DatasetRecordRead


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dataset_id** | **int** |  | 
**dataset_name** | **str** |  | 
**created_at** | **datetime** |  | 
**created_by_id** | **str** |  | 
**project_id** | **int** |  | 
**dataset_size** | **int** |  | 

## Example

```python
from pipeshift_sdk.models.dataset_record_read import DatasetRecordRead

# TODO update the JSON string below
json = "{}"
# create an instance of DatasetRecordRead from a JSON string
dataset_record_read_instance = DatasetRecordRead.from_json(json)
# print the JSON string representation of the object
print(DatasetRecordRead.to_json())

# convert the object into a dict
dataset_record_read_dict = dataset_record_read_instance.to_dict()
# create an instance of DatasetRecordRead from a dict
dataset_record_read_from_dict = DatasetRecordRead.from_dict(dataset_record_read_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


