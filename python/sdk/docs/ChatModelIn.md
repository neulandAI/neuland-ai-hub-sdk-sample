# ChatModelIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | **str** | Name of the LLM model the chat&#39;s next turn runs on. | 
**reasoning_effort** | [**ReasoningEffortEnum**](ReasoningEffortEnum.md) |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.chat_model_in import ChatModelIn

# TODO update the JSON string below
json = "{}"
# create an instance of ChatModelIn from a JSON string
chat_model_in_instance = ChatModelIn.from_json(json)
# print the JSON string representation of the object
print(ChatModelIn.to_json())

# convert the object into a dict
chat_model_in_dict = chat_model_in_instance.to_dict()
# create an instance of ChatModelIn from a dict
chat_model_in_from_dict = ChatModelIn.from_dict(chat_model_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


