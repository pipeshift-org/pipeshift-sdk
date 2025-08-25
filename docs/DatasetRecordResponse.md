# DatasetRecordResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[DatasetRecordWithDeveloperNames]**](DatasetRecordWithDeveloperNames.md) |  | 
**total** | **int** |  | 

## Example

```python
from pipeshift_sdk.models.dataset_record_response import DatasetRecordResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DatasetRecordResponse from a JSON string
dataset_record_response_instance = DatasetRecordResponse.from_json(json)
# print the JSON string representation of the object
print(DatasetRecordResponse.to_json())

# convert the object into a dict
dataset_record_response_dict = dataset_record_response_instance.to_dict()
# create an instance of DatasetRecordResponse from a dict
dataset_record_response_from_dict = DatasetRecordResponse.from_dict(dataset_record_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


