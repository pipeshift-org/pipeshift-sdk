# EmbeddingDefaultRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**inputs** | [**Inputs**](Inputs.md) |  | 
**truncate** | **bool** |  | [optional] [default to False]
**prompt_name** | **str** |  | [optional] 
**truncation_direction** | **str** |  | [optional] [default to 'Right']
**normalize** | **bool** |  | [optional] 
**model** | **str** |  | 
**no_pool** | **bool** |  | [optional] [default to False]

## Example

```python
from pipeshift_sdk.models.embedding_default_request import EmbeddingDefaultRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EmbeddingDefaultRequest from a JSON string
embedding_default_request_instance = EmbeddingDefaultRequest.from_json(json)
# print the JSON string representation of the object
print(EmbeddingDefaultRequest.to_json())

# convert the object into a dict
embedding_default_request_dict = embedding_default_request_instance.to_dict()
# create an instance of EmbeddingDefaultRequest from a dict
embedding_default_request_from_dict = EmbeddingDefaultRequest.from_dict(embedding_default_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


