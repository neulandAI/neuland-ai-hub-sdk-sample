# EntraGroupOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Entra object ID of the directory group. | 
**display_name** | **str** |  | 
**description** | **str** |  | 
**connection** | [**EntraGroupConnectionOut**](EntraGroupConnectionOut.md) |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.entra_group_out import EntraGroupOut

# TODO update the JSON string below
json = "{}"
# create an instance of EntraGroupOut from a JSON string
entra_group_out_instance = EntraGroupOut.from_json(json)
# print the JSON string representation of the object
print(EntraGroupOut.to_json())

# convert the object into a dict
entra_group_out_dict = entra_group_out_instance.to_dict()
# create an instance of EntraGroupOut from a dict
entra_group_out_from_dict = EntraGroupOut.from_dict(entra_group_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


