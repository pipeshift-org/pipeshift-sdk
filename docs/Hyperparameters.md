# Hyperparameters

Hyperparameters used for the task.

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
**r** | **int** | Hyperparameter R | [optional] [default to 64]
**lora_alpha** | **int** | Lora alpha | [optional] [default to 16]
**lora_dropout** | **float** | Lora dropout | [optional] [default to 0.0]
**bias** | **str** | Bias type | [optional] [default to 'none']
**lr_scheduler_type** | **str** | Learning rate scheduler type | [optional] [default to 'constant_with_warmup']
**weight_decay** | **float** | Weight decay | [optional] [default to 0.001]
**max_grad_norm** | **float** | Max gradient norm | [optional] [default to 0.3]
**max_seq_length** | **int** | Max sequence length | [optional] [default to 4096]
**language** | **str** | Language to fine tune upon | [optional] 

## Example

```python
from pipeshift_sdk.models.hyperparameters import Hyperparameters

# TODO update the JSON string below
json = "{}"
# create an instance of Hyperparameters from a JSON string
hyperparameters_instance = Hyperparameters.from_json(json)
# print the JSON string representation of the object
print(Hyperparameters.to_json())

# convert the object into a dict
hyperparameters_dict = hyperparameters_instance.to_dict()
# create an instance of Hyperparameters from a dict
hyperparameters_from_dict = Hyperparameters.from_dict(hyperparameters_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


