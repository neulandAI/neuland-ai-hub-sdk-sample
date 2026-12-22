# ScimConnectionIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**sso_connection_id** | **UUID** |  | [optional] 
**enabled** | **bool** |  | [optional] [default to False]

## Example

```python
from neuland_hub_sdk.models.scim_connection_in import ScimConnectionIn

# TODO update the JSON string below
json = "{}"
# create an instance of ScimConnectionIn from a JSON string
scim_connection_in_instance = ScimConnectionIn.from_json(json)
# print the JSON string representation of the object
print(ScimConnectionIn.to_json())

# convert the object into a dict
scim_connection_in_dict = scim_connection_in_instance.to_dict()
# create an instance of ScimConnectionIn from a dict
scim_connection_in_from_dict = ScimConnectionIn.from_dict(scim_connection_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


