# pipeshift_sdk.ArtifactsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_artifact**](ArtifactsApi.md#delete_artifact) | **DELETE** /api/v0/artifact/artifact/{artifact_id} | Delete Artifact
[**get_all_artifacts**](ArtifactsApi.md#get_all_artifacts) | **GET** /api/v0/artifact/ | Get All Artifacts
[**get_eligible_deployments**](ArtifactsApi.md#get_eligible_deployments) | **GET** /api/v0/artifact/{artifact_id}/eligible-deployments | Get Eligible Deployments
[**get_supported_gpus_for_artifact**](ArtifactsApi.md#get_supported_gpus_for_artifact) | **GET** /api/v0/artifact/{artifact_id}/get-supported-gpus | Get Supported Gpus For Artifact
[**save_artifact**](ArtifactsApi.md#save_artifact) | **POST** /api/v0/artifact/ | Save Artifact


# **delete_artifact**
> object delete_artifact(artifact_id, artifact_name)

Delete Artifact

Delete an artifact by artifact ID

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
    api_instance = pipeshift_sdk.ArtifactsApi(api_client)
    artifact_id = 56 # int | 
    artifact_name = 'artifact_name_example' # str | 

    try:
        # Delete Artifact
        api_response = api_instance.delete_artifact(artifact_id, artifact_name)
        print("The response of ArtifactsApi->delete_artifact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ArtifactsApi->delete_artifact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **artifact_id** | **int**|  | 
 **artifact_name** | **str**|  | 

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

# **get_all_artifacts**
> List[ArtifactBaseModel] get_all_artifacts()

Get All Artifacts

Retrieve all artifacts for the authenticated developer's project

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.artifact_base_model import ArtifactBaseModel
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
    api_instance = pipeshift_sdk.ArtifactsApi(api_client)

    try:
        # Get All Artifacts
        api_response = api_instance.get_all_artifacts()
        print("The response of ArtifactsApi->get_all_artifacts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ArtifactsApi->get_all_artifacts: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[ArtifactBaseModel]**](ArtifactBaseModel.md)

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

# **get_eligible_deployments**
> List[EligibleModelDeploymentRead] get_eligible_deployments(artifact_id)

Get Eligible Deployments

Retrieve eligible deployments for an lora artifact

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.eligible_model_deployment_read import EligibleModelDeploymentRead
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
    api_instance = pipeshift_sdk.ArtifactsApi(api_client)
    artifact_id = 56 # int | 

    try:
        # Get Eligible Deployments
        api_response = api_instance.get_eligible_deployments(artifact_id)
        print("The response of ArtifactsApi->get_eligible_deployments:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ArtifactsApi->get_eligible_deployments: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **artifact_id** | **int**|  | 

### Return type

[**List[EligibleModelDeploymentRead]**](EligibleModelDeploymentRead.md)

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

# **get_supported_gpus_for_artifact**
> List[GPUAssociationForArtifact] get_supported_gpus_for_artifact(artifact_id)

Get Supported Gpus For Artifact

Get the supported GPUs for an artifact by artifact ID

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.gpu_association_for_artifact import GPUAssociationForArtifact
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
    api_instance = pipeshift_sdk.ArtifactsApi(api_client)
    artifact_id = 56 # int | 

    try:
        # Get Supported Gpus For Artifact
        api_response = api_instance.get_supported_gpus_for_artifact(artifact_id)
        print("The response of ArtifactsApi->get_supported_gpus_for_artifact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ArtifactsApi->get_supported_gpus_for_artifact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **artifact_id** | **int**|  | 

### Return type

[**List[GPUAssociationForArtifact]**](GPUAssociationForArtifact.md)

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

# **save_artifact**
> ArtifactCreateResponse save_artifact(artifact_create_sdk)

Save Artifact

Create a new artifact from SDK.

### Example

* Bearer Authentication (HTTPBearer):

```python
import pipeshift_sdk
from pipeshift_sdk.models.artifact_create_response import ArtifactCreateResponse
from pipeshift_sdk.models.artifact_create_sdk import ArtifactCreateSDK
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
    api_instance = pipeshift_sdk.ArtifactsApi(api_client)
    artifact_create_sdk = pipeshift_sdk.ArtifactCreateSDK() # ArtifactCreateSDK | 

    try:
        # Save Artifact
        api_response = api_instance.save_artifact(artifact_create_sdk)
        print("The response of ArtifactsApi->save_artifact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ArtifactsApi->save_artifact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **artifact_create_sdk** | [**ArtifactCreateSDK**](ArtifactCreateSDK.md)|  | 

### Return type

[**ArtifactCreateResponse**](ArtifactCreateResponse.md)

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

