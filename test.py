import json
from pathlib import Path
from pprint import pprint
import pipeshift_sdk


configuration = pipeshift_sdk.Configuration(
    host="https://dev-api.pipeshift.com",
    access_token="psai_86mxBpqAMT4EKMSHJebkq2JuW93jGE7y2NXe7uAprnko6tLJ"
)

# Enter a context with an instance of the API client
with pipeshift_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = pipeshift_sdk.DatasetsApi(api_client)
    params = {"dataset_name": "t1223"}
    # try:
    #     file_path = Path("./test.json")
    #     file_tuple = (file_path.name, file_path.read_bytes())

    #     # Create Dataset Record
    #     api_response = api_instance.create_dataset(
    #         file_tuple, json.dumps(params))
    #     print("The response of DatasetsApi->create_dataset:\n")
    #     print(api_response)
    # except Exception as e:
    #     print("Exception when calling DatasetsApi->create_dataset: %s\n" % e)

    model_instance = pipeshift_sdk.ModelDeploymentApi(api_client)
    try:
        response = model_instance.get_model_deployments()
        pprint(response)
        response2 = model_instance.delete_model_deployment(
            deployment_name='test-70b', model_deployment_id=541)
        pprint(response2)
        response3 = model_instance.get_model_deployments()
        pprint(response3)

    except Exception as e:
        print(f"shit {e}")
