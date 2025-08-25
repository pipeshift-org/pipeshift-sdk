# ChatCompletionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | **str** |  | 
**messages** | [**List[ChatCompletionRequestMessagesInner]**](ChatCompletionRequestMessagesInner.md) |  | 
**tools** | [**List[ChatCompletionToolParam]**](ChatCompletionToolParam.md) |  | [optional] 
**tool_choice** | [**ToolChoice**](ToolChoice.md) |  | [optional] 
**temperature** | **float** |  | [optional] [default to 1]
**top_p** | **float** |  | [optional] [default to 1]
**top_k** | **int** |  | [optional] 
**n** | **int** |  | [optional] [default to 1]
**stream** | **bool** |  | [optional] [default to False]
**enable_thinking** | **bool** |  | [optional] 
**stop** | [**Stop**](Stop.md) |  | [optional] 
**max_tokens** | **int** |  | [optional] [default to 512]
**presence_penalty** | **float** |  | [optional] [default to 0]
**frequency_penalty** | **float** |  | [optional] [default to 0]
**repetition_penalty** | **float** |  | [optional] [default to 1.0]
**logit_bias** | **List[float]** |  | [optional] 
**user** | **str** |  | [optional] 

## Example

```python
from pipeshift_sdk.models.chat_completion_request import ChatCompletionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ChatCompletionRequest from a JSON string
chat_completion_request_instance = ChatCompletionRequest.from_json(json)
# print the JSON string representation of the object
print(ChatCompletionRequest.to_json())

# convert the object into a dict
chat_completion_request_dict = chat_completion_request_instance.to_dict()
# create an instance of ChatCompletionRequest from a dict
chat_completion_request_from_dict = ChatCompletionRequest.from_dict(chat_completion_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


