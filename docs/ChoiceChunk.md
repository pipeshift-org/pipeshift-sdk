# ChoiceChunk


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**index** | **int** |  | 
**delta** | [**ChoiceDelta**](ChoiceDelta.md) |  | 
**finish_reason** | [**FinishedReason**](FinishedReason.md) |  | 

## Example

```python
from pipeshift_sdk.models.choice_chunk import ChoiceChunk

# TODO update the JSON string below
json = "{}"
# create an instance of ChoiceChunk from a JSON string
choice_chunk_instance = ChoiceChunk.from_json(json)
# print the JSON string representation of the object
print(ChoiceChunk.to_json())

# convert the object into a dict
choice_chunk_dict = choice_chunk_instance.to_dict()
# create an instance of ChoiceChunk from a dict
choice_chunk_from_dict = ChoiceChunk.from_dict(choice_chunk_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


