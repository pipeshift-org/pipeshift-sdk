# DatasetRecordWithDeveloperNames


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dataset_id** | **int** |  | 
**dataset_name** | **str** |  | 
**created_at** | **datetime** |  | 
**created_by_name** | **str** |  | 
**project_id** | **int** |  | 
**dataset_size** | **int** |  | 

## Example

```python
from pipeshift_sdk.models.dataset_record_with_developer_names import DatasetRecordWithDeveloperNames

# TODO update the JSON string below
json = "{}"
# create an instance of DatasetRecordWithDeveloperNames from a JSON string
dataset_record_with_developer_names_instance = DatasetRecordWithDeveloperNames.from_json(json)
# print the JSON string representation of the object
print(DatasetRecordWithDeveloperNames.to_json())

# convert the object into a dict
dataset_record_with_developer_names_dict = dataset_record_with_developer_names_instance.to_dict()
# create an instance of DatasetRecordWithDeveloperNames from a dict
dataset_record_with_developer_names_from_dict = DatasetRecordWithDeveloperNames.from_dict(dataset_record_with_developer_names_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


