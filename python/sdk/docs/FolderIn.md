# FolderIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name of the folder, 1 to 64 characters after trimming. | 
**is_public** | **bool** | Whether everyone in the tenant sees the folder; needs the permission that public items of this kind need. | [optional] [default to False]

## Example

```python
from neuland_hub_sdk.models.folder_in import FolderIn

# TODO update the JSON string below
json = "{}"
# create an instance of FolderIn from a JSON string
folder_in_instance = FolderIn.from_json(json)
# print the JSON string representation of the object
print(FolderIn.to_json())

# convert the object into a dict
folder_in_dict = folder_in_instance.to_dict()
# create an instance of FolderIn from a dict
folder_in_from_dict = FolderIn.from_dict(folder_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


