# PromptFolder


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **datetime** | UTC timestamp when the record was created. | [optional] 
**updated_at** | **datetime** | UTC timestamp when the record was last updated. | [optional] 
**id** | **int** |  | [optional] 
**public_id** | **UUID** | Public, non-enumerable external identifier for the folder. | [optional] 
**tenant_id** | **int** | ID of the tenant the folder belongs to. | 
**creator_user_id** | **int** | ID of the user who created the folder; only they change it. | 
**name** | **str** | Name of the folder. | 
**is_public** | **bool** | Whether everyone in the tenant sees the folder. | [optional] [default to False]

## Example

```python
from neuland_hub_sdk.models.prompt_folder import PromptFolder

# TODO update the JSON string below
json = "{}"
# create an instance of PromptFolder from a JSON string
prompt_folder_instance = PromptFolder.from_json(json)
# print the JSON string representation of the object
print(PromptFolder.to_json())

# convert the object into a dict
prompt_folder_dict = prompt_folder_instance.to_dict()
# create an instance of PromptFolder from a dict
prompt_folder_from_dict = PromptFolder.from_dict(prompt_folder_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


