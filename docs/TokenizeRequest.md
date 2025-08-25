# TokenizeRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**add_special_tokens** | **bool** |  | [optional] [default to True]
**inputs** | [**Inputs1**](Inputs1.md) |  | 
**prompt_name** | **str** |  | [optional] 
**model** | **str** |  | 

## Example

```python
from pipeshift_sdk.models.tokenize_request import TokenizeRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TokenizeRequest from a JSON string
tokenize_request_instance = TokenizeRequest.from_json(json)
# print the JSON string representation of the object
print(TokenizeRequest.to_json())

# convert the object into a dict
tokenize_request_dict = tokenize_request_instance.to_dict()
# create an instance of TokenizeRequest from a dict
tokenize_request_from_dict = TokenizeRequest.from_dict(tokenize_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


