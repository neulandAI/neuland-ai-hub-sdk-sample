# AssistantVersionOut

One snapshot of the assistant's configuration, as the version history lists it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **int** |  | 
**instructions** | **str** |  | 
**temperature** | **float** |  | 
**reasoning_effort** | **str** |  | 
**similarity_top_k** | **int** |  | 
**input_type** | **str** |  | 
**form_fields** | **List[object]** |  | 
**restored_from_version** | **int** |  | 
**created_at** | **datetime** |  | 
**created_by_user_id** | **UUID** |  | 
**created_by_user_internal_id** | **int** |  | 
**llm_catalog** | [**VersionModelOut**](VersionModelOut.md) |  | 

## Example

```python
from neuland_hub_sdk.models.assistant_version_out import AssistantVersionOut

# TODO update the JSON string below
json = "{}"
# create an instance of AssistantVersionOut from a JSON string
assistant_version_out_instance = AssistantVersionOut.from_json(json)
# print the JSON string representation of the object
print(AssistantVersionOut.to_json())

# convert the object into a dict
assistant_version_out_dict = assistant_version_out_instance.to_dict()
# create an instance of AssistantVersionOut from a dict
assistant_version_out_from_dict = AssistantVersionOut.from_dict(assistant_version_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


