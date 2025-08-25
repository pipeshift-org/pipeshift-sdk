# CompletionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | **str** |  | 
**prompt** | **str** |  | 
**best_of** | **int** |  | [optional] [default to 1]
**echo** | **bool** |  | [optional] [default to False]
**frequency_penalty** | **float** |  | [optional] [default to 0]
**logit_bias** | **object** |  | [optional] 
**logprobs** | **int** |  | [optional] 
**max_tokens** | **int** |  | [optional] 
**n** | **int** |  | [optional] 
**presence_penalty** | **float** |  | [optional] 
**stop** | [**Stop1**](Stop1.md) |  | [optional] 
**stream** | **bool** |  | [optional] 
**suffix** | **str** |  | [optional] 
**temperature** | **float** |  | [optional] 
**top_p** | **float** |  | [optional] 
**top_k** | **int** |  | [optional] 
**repetition_penalty** | **float** |  | [optional] [default to 1.0]
**user** | **str** |  | [optional] 

## Example

```python
from pipeshift_sdk.models.completion_request import CompletionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CompletionRequest from a JSON string
completion_request_instance = CompletionRequest.from_json(json)
# print the JSON string representation of the object
print(CompletionRequest.to_json())

# convert the object into a dict
completion_request_dict = completion_request_instance.to_dict()
# create an instance of CompletionRequest from a dict
completion_request_from_dict = CompletionRequest.from_dict(completion_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


