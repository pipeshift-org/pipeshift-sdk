# TranscriptionVerboseResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**task** | **object** |  | 
**language** | **str** |  | 
**duration** | **float** | Audio duration in seconds | 
**text** | **str** |  | 
**words** | [**List[WordInfo]**](WordInfo.md) |  | 
**segments** | [**List[SegmentInfo]**](SegmentInfo.md) |  | 

## Example

```python
from pipeshift_sdk.models.transcription_verbose_response import TranscriptionVerboseResponse

# TODO update the JSON string below
json = "{}"
# create an instance of TranscriptionVerboseResponse from a JSON string
transcription_verbose_response_instance = TranscriptionVerboseResponse.from_json(json)
# print the JSON string representation of the object
print(TranscriptionVerboseResponse.to_json())

# convert the object into a dict
transcription_verbose_response_dict = transcription_verbose_response_instance.to_dict()
# create an instance of TranscriptionVerboseResponse from a dict
transcription_verbose_response_from_dict = TranscriptionVerboseResponse.from_dict(transcription_verbose_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


