# LibraryFolder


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
from neuland_hub_sdk.models.library_folder import LibraryFolder

# TODO update the JSON string below
json = "{}"
# create an instance of LibraryFolder from a JSON string
library_folder_instance = LibraryFolder.from_json(json)
# print the JSON string representation of the object
print(LibraryFolder.to_json())

# convert the object into a dict
library_folder_dict = library_folder_instance.to_dict()
# create an instance of LibraryFolder from a dict
library_folder_from_dict = LibraryFolder.from_dict(library_folder_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


