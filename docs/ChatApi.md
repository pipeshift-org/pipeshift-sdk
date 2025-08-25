# pipeshift_sdk.ChatApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**chat_completion**](ChatApi.md#chat_completion) | **POST** /api/v0/chat/completions | Chat Completions
[**chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post**](ChatApi.md#chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post) | **POST** /api/v0/org/{org_id}/deployment/{deployment_id}/chat/completions | Chat Completions
[**completions**](ChatApi.md#completions) | **POST** /api/v0/completions | Completions


# **chat_completion**
> ResponseChatCompletion chat_completion(chat_completion_request)

Chat Completions

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.chat_completion_request import ChatCompletionRequest
from pipeshift_sdk.models.response_chat_completion import ResponseChatCompletion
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
    api_instance = pipeshift_sdk.ChatApi(api_client)
    chat_completion_request = pipeshift_sdk.ChatCompletionRequest() # ChatCompletionRequest | 

    try:
        # Chat Completions
        api_response = api_instance.chat_completion(chat_completion_request)
        print("The response of ChatApi->chat_completion:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ChatApi->chat_completion: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_completion_request** | [**ChatCompletionRequest**](ChatCompletionRequest.md)|  | 

### Return type

[**ResponseChatCompletion**](ResponseChatCompletion.md)

### Authorization

[HTTPBearer](../README.md#HTTPBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post**
> ResponseChatCompletionsApiV0OrgOrgIdDeploymentDeploymentIdChatCompletionsPost chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post(org_id, deployment_id, chat_completion_request)

Chat Completions

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.chat_completion_request import ChatCompletionRequest
from pipeshift_sdk.models.response_chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post import ResponseChatCompletionsApiV0OrgOrgIdDeploymentDeploymentIdChatCompletionsPost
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
    api_instance = pipeshift_sdk.ChatApi(api_client)
    org_id = 56 # int | 
    deployment_id = 56 # int | 
    chat_completion_request = pipeshift_sdk.ChatCompletionRequest() # ChatCompletionRequest | 

    try:
        # Chat Completions
        api_response = api_instance.chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post(org_id, deployment_id, chat_completion_request)
        print("The response of ChatApi->chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ChatApi->chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **int**|  | 
 **deployment_id** | **int**|  | 
 **chat_completion_request** | [**ChatCompletionRequest**](ChatCompletionRequest.md)|  | 

### Return type

[**ResponseChatCompletionsApiV0OrgOrgIdDeploymentDeploymentIdChatCompletionsPost**](ResponseChatCompletionsApiV0OrgOrgIdDeploymentDeploymentIdChatCompletionsPost.md)

### Authorization

[HTTPBearer](../README.md#HTTPBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **completions**
> ResponseCompletions completions(completion_request)

Completions

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.completion_request import CompletionRequest
from pipeshift_sdk.models.response_completions import ResponseCompletions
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
    api_instance = pipeshift_sdk.ChatApi(api_client)
    completion_request = pipeshift_sdk.CompletionRequest() # CompletionRequest | 

    try:
        # Completions
        api_response = api_instance.completions(completion_request)
        print("The response of ChatApi->completions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ChatApi->completions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **completion_request** | [**CompletionRequest**](CompletionRequest.md)|  | 

### Return type

[**ResponseCompletions**](ResponseCompletions.md)

### Authorization

[HTTPBearer](../README.md#HTTPBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

