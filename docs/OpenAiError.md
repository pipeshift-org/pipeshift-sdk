# OpenAiError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | [**ErrorData**](ErrorData.md) |  | 

## Example

```python
from pipeshift_sdk.models.open_ai_error import OpenAiError

# TODO update the JSON string below
json = "{}"
# create an instance of OpenAiError from a JSON string
open_ai_error_instance = OpenAiError.from_json(json)
# print the JSON string representation of the object
print(OpenAiError.to_json())

# convert the object into a dict
open_ai_error_dict = open_ai_error_instance.to_dict()
# create an instance of OpenAiError from a dict
open_ai_error_from_dict = OpenAiError.from_dict(open_ai_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


