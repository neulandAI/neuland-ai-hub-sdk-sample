# LibraryUpdateIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | New display name for the library. | [optional] 
**description** | **str** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.library_update_in import LibraryUpdateIn

# TODO update the JSON string below
json = "{}"
# create an instance of LibraryUpdateIn from a JSON string
library_update_in_instance = LibraryUpdateIn.from_json(json)
# print the JSON string representation of the object
print(LibraryUpdateIn.to_json())

# convert the object into a dict
library_update_in_dict = library_update_in_instance.to_dict()
# create an instance of LibraryUpdateIn from a dict
library_update_in_from_dict = LibraryUpdateIn.from_dict(library_update_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


