# UserRoleOut

A role the current user holds (shown on their profile).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**public_id** | **UUID** | Public id of the role. | 
**key** | **str** | Stable role key. | 
**name** | **str** | Human-readable role name. | 
**is_system** | **bool** | Whether the role is built in. | 
**is_default** | **bool** | Whether new members of the tenant get this role. | 

## Example

```python
from neuland_hub_sdk.models.user_role_out import UserRoleOut

# TODO update the JSON string below
json = "{}"
# create an instance of UserRoleOut from a JSON string
user_role_out_instance = UserRoleOut.from_json(json)
# print the JSON string representation of the object
print(UserRoleOut.to_json())

# convert the object into a dict
user_role_out_dict = user_role_out_instance.to_dict()
# create an instance of UserRoleOut from a dict
user_role_out_from_dict = UserRoleOut.from_dict(user_role_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


