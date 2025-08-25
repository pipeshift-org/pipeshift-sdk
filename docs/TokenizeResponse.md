# TokenizeResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**text** | **str** |  | 
**special** | **bool** |  | 
**start** | **int** |  | 
**stop** | **int** |  | 

## Example

```python
from pipeshift_sdk.models.tokenize_response import TokenizeResponse

# TODO update the JSON string below
json = "{}"
# create an instance of TokenizeResponse from a JSON string
tokenize_response_instance = TokenizeResponse.from_json(json)
# print the JSON string representation of the object
print(TokenizeResponse.to_json())

# convert the object into a dict
tokenize_response_dict = tokenize_response_instance.to_dict()
# create an instance of TokenizeResponse from a dict
tokenize_response_from_dict = TokenizeResponse.from_dict(tokenize_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


