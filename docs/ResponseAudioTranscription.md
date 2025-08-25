# ResponseAudioTranscription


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
from pipeshift_sdk.models.response_audio_transcription import ResponseAudioTranscription

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseAudioTranscription from a JSON string
response_audio_transcription_instance = ResponseAudioTranscription.from_json(json)
# print the JSON string representation of the object
print(ResponseAudioTranscription.to_json())

# convert the object into a dict
response_audio_transcription_dict = response_audio_transcription_instance.to_dict()
# create an instance of ResponseAudioTranscription from a dict
response_audio_transcription_from_dict = ResponseAudioTranscription.from_dict(response_audio_transcription_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


