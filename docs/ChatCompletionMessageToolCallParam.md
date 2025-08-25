# ChatCompletionMessageToolCallParam


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**function** | [**Function**](Function.md) |  | 
**type** | **object** |  | 

## Example

```python
from pipeshift_sdk.models.chat_completion_message_tool_call_param import ChatCompletionMessageToolCallParam

# TODO update the JSON string below
json = "{}"
# create an instance of ChatCompletionMessageToolCallParam from a JSON string
chat_completion_message_tool_call_param_instance = ChatCompletionMessageToolCallParam.from_json(json)
# print the JSON string representation of the object
print(ChatCompletionMessageToolCallParam.to_json())

# convert the object into a dict
chat_completion_message_tool_call_param_dict = chat_completion_message_tool_call_param_instance.to_dict()
# create an instance of ChatCompletionMessageToolCallParam from a dict
chat_completion_message_tool_call_param_from_dict = ChatCompletionMessageToolCallParam.from_dict(chat_completion_message_tool_call_param_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


