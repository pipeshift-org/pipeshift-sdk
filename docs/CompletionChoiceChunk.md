# CompletionChoiceChunk


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**index** | **int** |  | 
**logprobs** | [**AnyOf**](AnyOf.md) |  | 
**text** | **str** |  | 
**finish_reason** | [**FinishedReason**](FinishedReason.md) |  | 

## Example

```python
from pipeshift_sdk.models.completion_choice_chunk import CompletionChoiceChunk

# TODO update the JSON string below
json = "{}"
# create an instance of CompletionChoiceChunk from a JSON string
completion_choice_chunk_instance = CompletionChoiceChunk.from_json(json)
# print the JSON string representation of the object
print(CompletionChoiceChunk.to_json())

# convert the object into a dict
completion_choice_chunk_dict = completion_choice_chunk_instance.to_dict()
# create an instance of CompletionChoiceChunk from a dict
completion_choice_chunk_from_dict = CompletionChoiceChunk.from_dict(completion_choice_chunk_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


