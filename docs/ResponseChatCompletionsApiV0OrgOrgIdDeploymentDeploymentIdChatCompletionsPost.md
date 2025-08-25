# ResponseChatCompletionsApiV0OrgOrgIdDeploymentDeploymentIdChatCompletionsPost


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**object** | **str** |  | [default to 'chat.completion.chunk']
**created** | **int** |  | 
**model** | **str** |  | 
**choices** | [**List[ChoiceChunk]**](ChoiceChunk.md) |  | 
**usage** | [**Usage**](Usage.md) |  | 
**error** | [**ErrorData**](ErrorData.md) |  | 

## Example

```python
from pipeshift_sdk.models.response_chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post import ResponseChatCompletionsApiV0OrgOrgIdDeploymentDeploymentIdChatCompletionsPost

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseChatCompletionsApiV0OrgOrgIdDeploymentDeploymentIdChatCompletionsPost from a JSON string
response_chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post_instance = ResponseChatCompletionsApiV0OrgOrgIdDeploymentDeploymentIdChatCompletionsPost.from_json(json)
# print the JSON string representation of the object
print(ResponseChatCompletionsApiV0OrgOrgIdDeploymentDeploymentIdChatCompletionsPost.to_json())

# convert the object into a dict
response_chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post_dict = response_chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post_instance.to_dict()
# create an instance of ResponseChatCompletionsApiV0OrgOrgIdDeploymentDeploymentIdChatCompletionsPost from a dict
response_chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post_from_dict = ResponseChatCompletionsApiV0OrgOrgIdDeploymentDeploymentIdChatCompletionsPost.from_dict(response_chat_completions_api_v0_org_org_id_deployment_deployment_id_chat_completions_post_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


