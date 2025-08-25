# ChatCompletionContentPartTextParam


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text** | **str** |  | 
**type** | **object** |  | 

## Example

```python
from pipeshift_sdk.models.chat_completion_content_part_text_param import ChatCompletionContentPartTextParam

# TODO update the JSON string below
json = "{}"
# create an instance of ChatCompletionContentPartTextParam from a JSON string
chat_completion_content_part_text_param_instance = ChatCompletionContentPartTextParam.from_json(json)
# print the JSON string representation of the object
print(ChatCompletionContentPartTextParam.to_json())

# convert the object into a dict
chat_completion_content_part_text_param_dict = chat_completion_content_part_text_param_instance.to_dict()
# create an instance of ChatCompletionContentPartTextParam from a dict
chat_completion_content_part_text_param_from_dict = ChatCompletionContentPartTextParam.from_dict(chat_completion_content_part_text_param_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


