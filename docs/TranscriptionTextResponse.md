# TranscriptionTextResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text** | **str** |  | 

## Example

```python
from pipeshift_sdk.models.transcription_text_response import TranscriptionTextResponse

# TODO update the JSON string below
json = "{}"
# create an instance of TranscriptionTextResponse from a JSON string
transcription_text_response_instance = TranscriptionTextResponse.from_json(json)
# print the JSON string representation of the object
print(TranscriptionTextResponse.to_json())

# convert the object into a dict
transcription_text_response_dict = transcription_text_response_instance.to_dict()
# create an instance of TranscriptionTextResponse from a dict
transcription_text_response_from_dict = TranscriptionTextResponse.from_dict(transcription_text_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


