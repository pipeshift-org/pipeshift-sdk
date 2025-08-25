# WordInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**word** | **str** |  | 
**language** | **str** |  | 
**probability** | **float** |  | 
**hallucination_score** | **float** |  | 
**start** | **float** |  | 
**end** | **float** |  | 
**speaker_id** | **str** |  | 

## Example

```python
from pipeshift_sdk.models.word_info import WordInfo

# TODO update the JSON string below
json = "{}"
# create an instance of WordInfo from a JSON string
word_info_instance = WordInfo.from_json(json)
# print the JSON string representation of the object
print(WordInfo.to_json())

# convert the object into a dict
word_info_dict = word_info_instance.to_dict()
# create an instance of WordInfo from a dict
word_info_from_dict = WordInfo.from_dict(word_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


