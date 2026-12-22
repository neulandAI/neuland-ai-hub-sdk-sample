# AssistantUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Display name of the assistant. Omit to keep the current name. | [optional] 
**model** | **str** |  | [optional] 
**avatar** | **str** |  | [optional] 
**avatar_color** | [**AvatarColor**](AvatarColor.md) |  | [optional] 
**description** | **str** |  | [optional] 
**description_show_in_chat** | **bool** | Whether to show the description inside the chat UI. | [optional] [default to False]
**predefined_prompts** | **List[str]** |  | [optional] 
**instructions** | **str** |  | [optional] 
**temperature** | **float** |  | [optional] 
**reasoning_effort** | [**ReasoningEffortEnum**](ReasoningEffortEnum.md) |  | [optional] 
**similarity_top_k** | **int** |  | [optional] 
**input_type** | [**AssistantInputTypeEnum**](AssistantInputTypeEnum.md) | Input mode: free-text prompt or structured form. | [optional] 
**form_fields** | [**List[FormField]**](FormField.md) |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.assistant_update import AssistantUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of AssistantUpdate from a JSON string
assistant_update_instance = AssistantUpdate.from_json(json)
# print the JSON string representation of the object
print(AssistantUpdate.to_json())

# convert the object into a dict
assistant_update_dict = assistant_update_instance.to_dict()
# create an instance of AssistantUpdate from a dict
assistant_update_from_dict = AssistantUpdate.from_dict(assistant_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


