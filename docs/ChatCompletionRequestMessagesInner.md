# ChatCompletionRequestMessagesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**role** | **object** |  | 
**content** | [**Content**](Content.md) |  | 
**tool_calls** | [**List[ChatCompletionMessageToolCallParam]**](ChatCompletionMessageToolCallParam.md) |  | [optional] 
**tool_call_id** | **str** |  | 

## Example

```python
from pipeshift_sdk.models.chat_completion_request_messages_inner import ChatCompletionRequestMessagesInner

# TODO update the JSON string below
json = "{}"
# create an instance of ChatCompletionRequestMessagesInner from a JSON string
chat_completion_request_messages_inner_instance = ChatCompletionRequestMessagesInner.from_json(json)
# print the JSON string representation of the object
print(ChatCompletionRequestMessagesInner.to_json())

# convert the object into a dict
chat_completion_request_messages_inner_dict = chat_completion_request_messages_inner_instance.to_dict()
# create an instance of ChatCompletionRequestMessagesInner from a dict
chat_completion_request_messages_inner_from_dict = ChatCompletionRequestMessagesInner.from_dict(chat_completion_request_messages_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


