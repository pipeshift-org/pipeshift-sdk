# pipeshift_sdk.ModelDeploymentApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_model_deployment**](ModelDeploymentApi.md#create_model_deployment) | **POST** /api/v0/model-deployment/ | Create Model Deployment
[**delete_model_deployment**](ModelDeploymentApi.md#delete_model_deployment) | **DELETE** /api/v0/model-deployment/model-deployment/{model_deployment_id} | Delete Model Deployment
[**get_model_deployments**](ModelDeploymentApi.md#get_model_deployments) | **GET** /api/v0/model-deployment/ | Get All Model Deployments Under Projects
[**retry_model_deployment**](ModelDeploymentApi.md#retry_model_deployment) | **POST** /api/v0/model-deployment/{model_deployment_id}/retry | Retry Model Deployment
[**update_model_deployment**](ModelDeploymentApi.md#update_model_deployment) | **PATCH** /api/v0/model-deployment/{model_deployment_id}/config | Update Model Deployment Config
[**wake_model_deployment**](ModelDeploymentApi.md#wake_model_deployment) | **POST** /api/v0/model-deployment/{model_deployment_id}/wake | Wake Model Deployment


# **create_model_deployment**
> ModelDeploymentRead create_model_deployment(model_deployment_artifact)

Create Model Deployment

Create a new model deployment.

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.model_deployment_artifact import ModelDeploymentArtifact
from pipeshift_sdk.models.model_deployment_read import ModelDeploymentRead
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
    api_instance = pipeshift_sdk.ModelDeploymentApi(api_client)
    model_deployment_artifact = pipeshift_sdk.ModelDeploymentArtifact() # ModelDeploymentArtifact | 

    try:
        # Create Model Deployment
        api_response = api_instance.create_model_deployment(model_deployment_artifact)
        print("The response of ModelDeploymentApi->create_model_deployment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ModelDeploymentApi->create_model_deployment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **model_deployment_artifact** | [**ModelDeploymentArtifact**](ModelDeploymentArtifact.md)|  | 

### Return type

[**ModelDeploymentRead**](ModelDeploymentRead.md)

### Authorization

[HTTPBearer](../README.md#HTTPBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_model_deployment**
> object delete_model_deployment(model_deployment_id, deployment_name, pause=pause)

Delete Model Deployment

Delete a model deployment.

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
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
    api_instance = pipeshift_sdk.ModelDeploymentApi(api_client)
    model_deployment_id = 56 # int | 
    deployment_name = 'deployment_name_example' # str | 
    pause = False # bool |  (optional) (default to False)

    try:
        # Delete Model Deployment
        api_response = api_instance.delete_model_deployment(model_deployment_id, deployment_name, pause=pause)
        print("The response of ModelDeploymentApi->delete_model_deployment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ModelDeploymentApi->delete_model_deployment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **model_deployment_id** | **int**|  | 
 **deployment_name** | **str**|  | 
 **pause** | **bool**|  | [optional] [default to False]

### Return type

**object**

### Authorization

[HTTPBearer](../README.md#HTTPBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_model_deployments**
> List[ModelDeploymentApiRead] get_model_deployments()

Get All Model Deployments Under Projects

Retrieve all models under a project

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.model_deployment_api_read import ModelDeploymentApiRead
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
    api_instance = pipeshift_sdk.ModelDeploymentApi(api_client)

    try:
        # Get All Model Deployments Under Projects
        api_response = api_instance.get_model_deployments()
        print("The response of ModelDeploymentApi->get_model_deployments:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ModelDeploymentApi->get_model_deployments: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[ModelDeploymentApiRead]**](ModelDeploymentApiRead.md)

### Authorization

[HTTPBearer](../README.md#HTTPBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **retry_model_deployment**
> ModelDeploymentRead retry_model_deployment(model_deployment_id)

Retry Model Deployment

Retry a specific model_deployment by ID under a project.

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.model_deployment_read import ModelDeploymentRead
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
    api_instance = pipeshift_sdk.ModelDeploymentApi(api_client)
    model_deployment_id = 56 # int | 

    try:
        # Retry Model Deployment
        api_response = api_instance.retry_model_deployment(model_deployment_id)
        print("The response of ModelDeploymentApi->retry_model_deployment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ModelDeploymentApi->retry_model_deployment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **model_deployment_id** | **int**|  | 

### Return type

[**ModelDeploymentRead**](ModelDeploymentRead.md)

### Authorization

[HTTPBearer](../README.md#HTTPBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_model_deployment**
> object update_model_deployment(model_deployment_id, model_deployment_metadata_input)

Update Model Deployment Config

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.model_deployment_metadata_input import ModelDeploymentMetadataInput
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
    api_instance = pipeshift_sdk.ModelDeploymentApi(api_client)
    model_deployment_id = 56 # int | 
    model_deployment_metadata_input = pipeshift_sdk.ModelDeploymentMetadataInput() # ModelDeploymentMetadataInput | 

    try:
        # Update Model Deployment Config
        api_response = api_instance.update_model_deployment(model_deployment_id, model_deployment_metadata_input)
        print("The response of ModelDeploymentApi->update_model_deployment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ModelDeploymentApi->update_model_deployment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **model_deployment_id** | **int**|  | 
 **model_deployment_metadata_input** | [**ModelDeploymentMetadataInput**](ModelDeploymentMetadataInput.md)|  | 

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

# **wake_model_deployment**
> object wake_model_deployment(model_deployment_id)

Wake Model Deployment

Wake a model deployment.

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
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
    api_instance = pipeshift_sdk.ModelDeploymentApi(api_client)
    model_deployment_id = 56 # int | 

    try:
        # Wake Model Deployment
        api_response = api_instance.wake_model_deployment(model_deployment_id)
        print("The response of ModelDeploymentApi->wake_model_deployment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ModelDeploymentApi->wake_model_deployment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **model_deployment_id** | **int**|  | 

### Return type

**object**

### Authorization

[HTTPBearer](../README.md#HTTPBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

