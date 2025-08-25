# ASRHyperparametersInput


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
**language** | **str** | Language to fine tune upon | [optional] 
**lr_scheduler_type** | **str** | Learning rate scheduler type | [optional] [default to 'constant_with_warmup']
**r** | **int** | Hyperparameter R | [optional] [default to 64]
**lora_alpha** | **int** | Lora alpha | [optional] [default to 16]
**lora_dropout** | **float** | Lora dropout | [optional] [default to 0.0]
**bias** | **str** | Bias type | [optional] [default to 'none']

## Example

```python
from pipeshift_sdk.models.asr_hyperparameters_input import ASRHyperparametersInput

# TODO update the JSON string below
json = "{}"
# create an instance of ASRHyperparametersInput from a JSON string
asr_hyperparameters_input_instance = ASRHyperparametersInput.from_json(json)
# print the JSON string representation of the object
print(ASRHyperparametersInput.to_json())

# convert the object into a dict
asr_hyperparameters_input_dict = asr_hyperparameters_input_instance.to_dict()
# create an instance of ASRHyperparametersInput from a dict
asr_hyperparameters_input_from_dict = ASRHyperparametersInput.from_dict(asr_hyperparameters_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


