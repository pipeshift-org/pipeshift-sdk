# pipeshift_sdk.AudioApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**audio_transcription**](AudioApi.md#audio_transcription) | **POST** /api/v0/audio/transcriptions | Audio Transcription


# **audio_transcription**
> ResponseAudioTranscription audio_transcription(model, file=file, file_url=file_url, language=language, response_format=response_format, timestamp_granularities=timestamp_granularities, temperature=temperature, alignment_model=alignment_model, vad_method=vad_method, no_align=no_align, diarize=diarize, min_speakers=min_speakers, max_speakers=max_speakers)

Audio Transcription

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.response_audio_transcription import ResponseAudioTranscription
from pipeshift_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = pipeshift_sdk.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: HTTPBearer
configuration = pipeshift_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with pipeshift_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = pipeshift_sdk.AudioApi(api_client)
    model = 'model_example' # str | 
    file = None # bytearray |  (optional)
    file_url = 'file_url_example' # str |  (optional)
    language = 'language_example' # str |  (optional)
    response_format = json # str |  (optional) (default to json)
    timestamp_granularities = ['timestamp_granularities_example'] # List[str] |  (optional)
    temperature = 0.0 # float |  (optional) (default to 0.0)
    alignment_model = 'alignment_model_example' # str |  (optional)
    vad_method = pyannote # str |  (optional) (default to pyannote)
    no_align = False # bool |  (optional) (default to False)
    diarize = False # bool |  (optional) (default to False)
    min_speakers = 56 # int |  (optional)
    max_speakers = 56 # int |  (optional)

    try:
        # Audio Transcription
        api_response = api_instance.audio_transcription(model, file=file, file_url=file_url, language=language, response_format=response_format, timestamp_granularities=timestamp_granularities, temperature=temperature, alignment_model=alignment_model, vad_method=vad_method, no_align=no_align, diarize=diarize, min_speakers=min_speakers, max_speakers=max_speakers)
        print("The response of AudioApi->audio_transcription:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AudioApi->audio_transcription: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **model** | **str**|  | 
 **file** | **bytearray**|  | [optional] 
 **file_url** | **str**|  | [optional] 
 **language** | **str**|  | [optional] 
 **response_format** | **str**|  | [optional] [default to json]
 **timestamp_granularities** | [**List[str]**](str.md)|  | [optional] 
 **temperature** | **float**|  | [optional] [default to 0.0]
 **alignment_model** | **str**|  | [optional] 
 **vad_method** | **str**|  | [optional] [default to pyannote]
 **no_align** | **bool**|  | [optional] [default to False]
 **diarize** | **bool**|  | [optional] [default to False]
 **min_speakers** | **int**|  | [optional] 
 **max_speakers** | **int**|  | [optional] 

### Return type

[**ResponseAudioTranscription**](ResponseAudioTranscription.md)

### Authorization

[HTTPBearer](../README.md#HTTPBearer)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

