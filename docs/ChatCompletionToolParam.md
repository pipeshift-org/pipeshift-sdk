# ChatCompletionToolParam


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**function** | [**FunctionDefinition**](FunctionDefinition.md) |  | 
**type** | **object** |  | 

## Example

```python
from pipeshift_sdk.models.chat_completion_tool_param import ChatCompletionToolParam

# TODO update the JSON string below
json = "{}"
# create an instance of ChatCompletionToolParam from a JSON string
chat_completion_tool_param_instance = ChatCompletionToolParam.from_json(json)
# print the JSON string representation of the object
print(ChatCompletionToolParam.to_json())

# convert the object into a dict
chat_completion_tool_param_dict = chat_completion_tool_param_instance.to_dict()
# create an instance of ChatCompletionToolParam from a dict
chat_completion_tool_param_from_dict = ChatCompletionToolParam.from_dict(chat_completion_tool_param_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


