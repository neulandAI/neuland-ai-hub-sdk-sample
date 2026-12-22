# FolderUpdateIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | New name, 1 to 64 characters after trimming. | [optional] 
**is_public** | **bool** | True shares the folder with the tenant (needs the permission public items of this kind need); false makes it private again. | [optional] 

## Example

```python
from neuland_hub_sdk.models.folder_update_in import FolderUpdateIn

# TODO update the JSON string below
json = "{}"
# create an instance of FolderUpdateIn from a JSON string
folder_update_in_instance = FolderUpdateIn.from_json(json)
# print the JSON string representation of the object
print(FolderUpdateIn.to_json())

# convert the object into a dict
folder_update_in_dict = folder_update_in_instance.to_dict()
# create an instance of FolderUpdateIn from a dict
folder_update_in_from_dict = FolderUpdateIn.from_dict(folder_update_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


