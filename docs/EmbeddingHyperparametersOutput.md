# EmbeddingHyperparametersOutput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**epochs** | **int** | Number of epochs | [default to 3]
**batch_size** | **int** | Batch size | [default to 2]
**learning_rate** | **float** | Learning rate | [default to 1.0E-5]
**seed** | **int** | Random seed | [default to 42]
**bf16** | **str** | BF16 setting | [default to 'True']
**wandb_token** | **str** | WANDB token | [default to 'none']
**warmup_ratio** | **float** | Warmup ratio | [default to 0.03]
**gradient_accumulation_steps** | **int** | Gradient accumulation steps | [default to 1]
**type** | **object** |  | 
**lr_scheduler_type** | **str** | Learning rate scheduler type | [default to 'cosine']

## Example

```python
from pipeshift_sdk.models.embedding_hyperparameters_output import EmbeddingHyperparametersOutput

# TODO update the JSON string below
json = "{}"
# create an instance of EmbeddingHyperparametersOutput from a JSON string
embedding_hyperparameters_output_instance = EmbeddingHyperparametersOutput.from_json(json)
# print the JSON string representation of the object
print(EmbeddingHyperparametersOutput.to_json())

# convert the object into a dict
embedding_hyperparameters_output_dict = embedding_hyperparameters_output_instance.to_dict()
# create an instance of EmbeddingHyperparametersOutput from a dict
embedding_hyperparameters_output_from_dict = EmbeddingHyperparametersOutput.from_dict(embedding_hyperparameters_output_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


