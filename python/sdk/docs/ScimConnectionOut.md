# ScimConnectionOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | Public id of the connection. | 
**name** | **str** |  | 
**sso_connection_id** | **UUID** |  | 
**enabled** | **bool** |  | 
**scim_base_url** | **str** | The URL to enter at the IdP. | 
**tokens** | [**List[ScimTokenOut]**](ScimTokenOut.md) |  | 

## Example

```python
from neuland_hub_sdk.models.scim_connection_out import ScimConnectionOut

# TODO update the JSON string below
json = "{}"
# create an instance of ScimConnectionOut from a JSON string
scim_connection_out_instance = ScimConnectionOut.from_json(json)
# print the JSON string representation of the object
print(ScimConnectionOut.to_json())

# convert the object into a dict
scim_connection_out_dict = scim_connection_out_instance.to_dict()
# create an instance of ScimConnectionOut from a dict
scim_connection_out_from_dict = ScimConnectionOut.from_dict(scim_connection_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


