# ChatCompletionContentPartImageParam


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**image_url** | [**ImageUrlParam**](ImageUrlParam.md) |  | 
**type** | **object** |  | 

## Example

```python
from pipeshift_sdk.models.chat_completion_content_part_image_param import ChatCompletionContentPartImageParam

# TODO update the JSON string below
json = "{}"
# create an instance of ChatCompletionContentPartImageParam from a JSON string
chat_completion_content_part_image_param_instance = ChatCompletionContentPartImageParam.from_json(json)
# print the JSON string representation of the object
print(ChatCompletionContentPartImageParam.to_json())

# convert the object into a dict
chat_completion_content_part_image_param_dict = chat_completion_content_part_image_param_instance.to_dict()
# create an instance of ChatCompletionContentPartImageParam from a dict
chat_completion_content_part_image_param_from_dict = ChatCompletionContentPartImageParam.from_dict(chat_completion_content_part_image_param_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


