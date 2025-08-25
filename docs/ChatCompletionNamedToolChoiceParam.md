# ChatCompletionNamedToolChoiceParam


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**function** | [**FunctionToolChoice**](FunctionToolChoice.md) |  | 
**type** | **object** |  | 

## Example

```python
from pipeshift_sdk.models.chat_completion_named_tool_choice_param import ChatCompletionNamedToolChoiceParam

# TODO update the JSON string below
json = "{}"
# create an instance of ChatCompletionNamedToolChoiceParam from a JSON string
chat_completion_named_tool_choice_param_instance = ChatCompletionNamedToolChoiceParam.from_json(json)
# print the JSON string representation of the object
print(ChatCompletionNamedToolChoiceParam.to_json())

# convert the object into a dict
chat_completion_named_tool_choice_param_dict = chat_completion_named_tool_choice_param_instance.to_dict()
# create an instance of ChatCompletionNamedToolChoiceParam from a dict
chat_completion_named_tool_choice_param_from_dict = ChatCompletionNamedToolChoiceParam.from_dict(chat_completion_named_tool_choice_param_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


