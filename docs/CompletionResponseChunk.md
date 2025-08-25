# CompletionResponseChunk


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**object** | **str** |  | [default to 'text_completion']
**created** | **int** |  | 
**model** | **str** |  | 
**choices** | [**List[CompletionChoiceChunk]**](CompletionChoiceChunk.md) |  | 

## Example

```python
from pipeshift_sdk.models.completion_response_chunk import CompletionResponseChunk

# TODO update the JSON string below
json = "{}"
# create an instance of CompletionResponseChunk from a JSON string
completion_response_chunk_instance = CompletionResponseChunk.from_json(json)
# print the JSON string representation of the object
print(CompletionResponseChunk.to_json())

# convert the object into a dict
completion_response_chunk_dict = completion_response_chunk_instance.to_dict()
# create an instance of CompletionResponseChunk from a dict
completion_response_chunk_from_dict = CompletionResponseChunk.from_dict(completion_response_chunk_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


