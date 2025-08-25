# LLMHyperparametersInput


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
**lr_scheduler_type** | **str** | Learning rate scheduler type | [optional] [default to 'constant']
**weight_decay** | **float** | Weight decay | [optional] [default to 0.001]
**max_grad_norm** | **float** | Max gradient norm | [optional] [default to 0.3]
**max_seq_length** | **int** | Max sequence length | [optional] [default to 4096]

## Example

```python
from pipeshift_sdk.models.llm_hyperparameters_input import LLMHyperparametersInput

# TODO update the JSON string below
json = "{}"
# create an instance of LLMHyperparametersInput from a JSON string
llm_hyperparameters_input_instance = LLMHyperparametersInput.from_json(json)
# print the JSON string representation of the object
print(LLMHyperparametersInput.to_json())

# convert the object into a dict
llm_hyperparameters_input_dict = llm_hyperparameters_input_instance.to_dict()
# create an instance of LLMHyperparametersInput from a dict
llm_hyperparameters_input_from_dict = LLMHyperparametersInput.from_dict(llm_hyperparameters_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


