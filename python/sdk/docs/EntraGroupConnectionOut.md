# EntraGroupConnectionOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | Public id of the SSO connection. | 
**name** | **str** | Label of the SSO connection. | 

## Example

```python
from neuland_hub_sdk.models.entra_group_connection_out import EntraGroupConnectionOut

# TODO update the JSON string below
json = "{}"
# create an instance of EntraGroupConnectionOut from a JSON string
entra_group_connection_out_instance = EntraGroupConnectionOut.from_json(json)
# print the JSON string representation of the object
print(EntraGroupConnectionOut.to_json())

# convert the object into a dict
entra_group_connection_out_dict = entra_group_connection_out_instance.to_dict()
# create an instance of EntraGroupConnectionOut from a dict
entra_group_connection_out_from_dict = EntraGroupConnectionOut.from_dict(entra_group_connection_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


