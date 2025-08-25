# pipeshift_sdk.EmbeddingGenerationApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**batch_embedding_gen**](EmbeddingGenerationApi.md#batch_embedding_gen) | **POST** /api/v0/embeddings/batch | Embedding Batch Generation
[**embedding_gen**](EmbeddingGenerationApi.md#embedding_gen) | **POST** /api/v0/embeddings | Embedding Generation
[**get_embedding_model_info**](EmbeddingGenerationApi.md#get_embedding_model_info) | **GET** /api/v0/embeddings | Get Embedding Model Info
[**tokenize**](EmbeddingGenerationApi.md#tokenize) | **POST** /api/v0/embeddings/tokenize | Tokenize Inputs For Embedding


# **batch_embedding_gen**
> object batch_embedding_gen(embedding_default_request)

Embedding Batch Generation

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.embedding_default_request import EmbeddingDefaultRequest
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
    api_instance = pipeshift_sdk.EmbeddingGenerationApi(api_client)
    embedding_default_request = pipeshift_sdk.EmbeddingDefaultRequest() # EmbeddingDefaultRequest | 

    try:
        # Embedding Batch Generation
        api_response = api_instance.batch_embedding_gen(embedding_default_request)
        print("The response of EmbeddingGenerationApi->batch_embedding_gen:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmbeddingGenerationApi->batch_embedding_gen: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **embedding_default_request** | [**EmbeddingDefaultRequest**](EmbeddingDefaultRequest.md)|  | 

### Return type

**object**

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

# **embedding_gen**
> object embedding_gen(open_ai_embedding_gen_request)

Embedding Generation

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.open_ai_embedding_gen_request import OpenAIEmbeddingGenRequest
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
    api_instance = pipeshift_sdk.EmbeddingGenerationApi(api_client)
    open_ai_embedding_gen_request = pipeshift_sdk.OpenAIEmbeddingGenRequest() # OpenAIEmbeddingGenRequest | 

    try:
        # Embedding Generation
        api_response = api_instance.embedding_gen(open_ai_embedding_gen_request)
        print("The response of EmbeddingGenerationApi->embedding_gen:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmbeddingGenerationApi->embedding_gen: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **open_ai_embedding_gen_request** | [**OpenAIEmbeddingGenRequest**](OpenAIEmbeddingGenRequest.md)|  | 

### Return type

**object**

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

# **get_embedding_model_info**
> object get_embedding_model_info(model_info_request)

Get Embedding Model Info

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.model_info_request import ModelInfoRequest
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
    api_instance = pipeshift_sdk.EmbeddingGenerationApi(api_client)
    model_info_request = pipeshift_sdk.ModelInfoRequest() # ModelInfoRequest | 

    try:
        # Get Embedding Model Info
        api_response = api_instance.get_embedding_model_info(model_info_request)
        print("The response of EmbeddingGenerationApi->get_embedding_model_info:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmbeddingGenerationApi->get_embedding_model_info: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **model_info_request** | [**ModelInfoRequest**](ModelInfoRequest.md)|  | 

### Return type

**object**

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

# **tokenize**
> List[List[TokenizeResponse]] tokenize(tokenize_request)

Tokenize Inputs For Embedding

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.tokenize_request import TokenizeRequest
from pipeshift_sdk.models.tokenize_response import TokenizeResponse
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
    api_instance = pipeshift_sdk.EmbeddingGenerationApi(api_client)
    tokenize_request = pipeshift_sdk.TokenizeRequest() # TokenizeRequest | 

    try:
        # Tokenize Inputs For Embedding
        api_response = api_instance.tokenize(tokenize_request)
        print("The response of EmbeddingGenerationApi->tokenize:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmbeddingGenerationApi->tokenize: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tokenize_request** | [**TokenizeRequest**](TokenizeRequest.md)|  | 

### Return type

**List[List[TokenizeResponse]]**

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

