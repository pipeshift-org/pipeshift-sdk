# OpenAIEmbeddingGenRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**input** | **str** |  | 
**encoding_format** | **str** |  | [optional] 
**model** | **str** |  | 

## Example

```python
from pipeshift_sdk.models.open_ai_embedding_gen_request import OpenAIEmbeddingGenRequest

# TODO update the JSON string below
json = "{}"
# create an instance of OpenAIEmbeddingGenRequest from a JSON string
open_ai_embedding_gen_request_instance = OpenAIEmbeddingGenRequest.from_json(json)
# print the JSON string representation of the object
print(OpenAIEmbeddingGenRequest.to_json())

# convert the object into a dict
open_ai_embedding_gen_request_dict = open_ai_embedding_gen_request_instance.to_dict()
# create an instance of OpenAIEmbeddingGenRequest from a dict
open_ai_embedding_gen_request_from_dict = OpenAIEmbeddingGenRequest.from_dict(open_ai_embedding_gen_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


