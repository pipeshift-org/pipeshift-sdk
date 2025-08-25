# ResponseChatCompletion


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**object** | **str** |  | [default to 'chat.completion.chunk']
**created** | **int** |  | 
**model** | **str** |  | 
**choices** | [**List[ChoiceChunk]**](ChoiceChunk.md) |  | 
**usage** | [**Usage**](Usage.md) |  | 
**error** | [**ErrorData**](ErrorData.md) |  | 

## Example

```python
from pipeshift_sdk.models.response_chat_completion import ResponseChatCompletion

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseChatCompletion from a JSON string
response_chat_completion_instance = ResponseChatCompletion.from_json(json)
# print the JSON string representation of the object
print(ResponseChatCompletion.to_json())

# convert the object into a dict
response_chat_completion_dict = response_chat_completion_instance.to_dict()
# create an instance of ResponseChatCompletion from a dict
response_chat_completion_from_dict = ResponseChatCompletion.from_dict(response_chat_completion_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


