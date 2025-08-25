# EmbeddingHyperparametersInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**epochs** | **int** | Number of epochs | [optional] [default to 3]
**batch_size** | **int** | Batch size | [optional] [default to 2]
**learning_rate** | **float** | Learning rate | [optional] [default to 1.0E-5]
**seed** | **int** | Random seed | [optional] [default to 42]
**bf16** | **str** | BF16 setting | [optional] [default to 'True']
**wandb_token** | **str** | WANDB token | [optional] [default to 'none']
**warmup_ratio** | **float** | Warmup ratio | [optional] [default to 0.03]
**gradient_accumulation_steps** | **int** | Gradient accumulation steps | [optional] [default to 1]
**type** | **object** |  | 
**lr_scheduler_type** | **str** | Learning rate scheduler type | [optional] [default to 'cosine']

## Example

```python
from pipeshift_sdk.models.embedding_hyperparameters_input import EmbeddingHyperparametersInput

# TODO update the JSON string below
json = "{}"
# create an instance of EmbeddingHyperparametersInput from a JSON string
embedding_hyperparameters_input_instance = EmbeddingHyperparametersInput.from_json(json)
# print the JSON string representation of the object
print(EmbeddingHyperparametersInput.to_json())

# convert the object into a dict
embedding_hyperparameters_input_dict = embedding_hyperparameters_input_instance.to_dict()
# create an instance of EmbeddingHyperparametersInput from a dict
embedding_hyperparameters_input_from_dict = EmbeddingHyperparametersInput.from_dict(embedding_hyperparameters_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


