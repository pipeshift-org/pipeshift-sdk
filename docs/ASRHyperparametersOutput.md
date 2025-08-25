# ASRHyperparametersOutput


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
**language** | **str** | Language to fine tune upon | 
**lr_scheduler_type** | **str** | Learning rate scheduler type | [default to 'constant_with_warmup']
**r** | **int** | Hyperparameter R | [default to 64]
**lora_alpha** | **int** | Lora alpha | [default to 16]
**lora_dropout** | **float** | Lora dropout | [default to 0.0]
**bias** | **str** | Bias type | [default to 'none']

## Example

```python
from pipeshift_sdk.models.asr_hyperparameters_output import ASRHyperparametersOutput

# TODO update the JSON string below
json = "{}"
# create an instance of ASRHyperparametersOutput from a JSON string
asr_hyperparameters_output_instance = ASRHyperparametersOutput.from_json(json)
# print the JSON string representation of the object
print(ASRHyperparametersOutput.to_json())

# convert the object into a dict
asr_hyperparameters_output_dict = asr_hyperparameters_output_instance.to_dict()
# create an instance of ASRHyperparametersOutput from a dict
asr_hyperparameters_output_from_dict = ASRHyperparametersOutput.from_dict(asr_hyperparameters_output_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


