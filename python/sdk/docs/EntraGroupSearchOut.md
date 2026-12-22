# EntraGroupSearchOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[EntraGroupOut]**](EntraGroupOut.md) | Groups of all read directories. | 
**next** | **str** |  | 
**directories** | [**List[EntraDirectoryStatusOut]**](EntraDirectoryStatusOut.md) | Status of each directory read for this page. | [optional] 

## Example

```python
from neuland_hub_sdk.models.entra_group_search_out import EntraGroupSearchOut

# TODO update the JSON string below
json = "{}"
# create an instance of EntraGroupSearchOut from a JSON string
entra_group_search_out_instance = EntraGroupSearchOut.from_json(json)
# print the JSON string representation of the object
print(EntraGroupSearchOut.to_json())

# convert the object into a dict
entra_group_search_out_dict = entra_group_search_out_instance.to_dict()
# create an instance of EntraGroupSearchOut from a dict
entra_group_search_out_from_dict = EntraGroupSearchOut.from_dict(entra_group_search_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


