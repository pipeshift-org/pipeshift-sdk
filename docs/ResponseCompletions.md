# ResponseCompletions


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**object** | **str** |  | [default to 'text_completion']
**created** | **int** |  | 
**model** | **str** |  | 
**choices** | [**List[CompletionChoiceChunk]**](CompletionChoiceChunk.md) |  | 
**usage** | [**Usage**](Usage.md) |  | 
**error** | [**ErrorData**](ErrorData.md) |  | 

## Example

```python
from pipeshift_sdk.models.response_completions import ResponseCompletions

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseCompletions from a JSON string
response_completions_instance = ResponseCompletions.from_json(json)
# print the JSON string representation of the object
print(ResponseCompletions.to_json())

# convert the object into a dict
response_completions_dict = response_completions_instance.to_dict()
# create an instance of ResponseCompletions from a dict
response_completions_from_dict = ResponseCompletions.from_dict(response_completions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


