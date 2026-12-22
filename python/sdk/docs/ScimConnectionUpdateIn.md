# ScimConnectionUpdateIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**sso_connection_id** | **UUID** |  | [optional] 
**enabled** | **bool** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.scim_connection_update_in import ScimConnectionUpdateIn

# TODO update the JSON string below
json = "{}"
# create an instance of ScimConnectionUpdateIn from a JSON string
scim_connection_update_in_instance = ScimConnectionUpdateIn.from_json(json)
# print the JSON string representation of the object
print(ScimConnectionUpdateIn.to_json())

# convert the object into a dict
scim_connection_update_in_dict = scim_connection_update_in_instance.to_dict()
# create an instance of ScimConnectionUpdateIn from a dict
scim_connection_update_in_from_dict = ScimConnectionUpdateIn.from_dict(scim_connection_update_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


