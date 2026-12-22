# ScimTokenOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | Public id of the token. | 
**hint** | **str** | Last 4 characters of the token. | 
**created_at** | **datetime** |  | 
**expires_at** | **datetime** |  | 
**last_used_at** | **datetime** |  | 
**revoked_at** | **datetime** |  | 

## Example

```python
from neuland_hub_sdk.models.scim_token_out import ScimTokenOut

# TODO update the JSON string below
json = "{}"
# create an instance of ScimTokenOut from a JSON string
scim_token_out_instance = ScimTokenOut.from_json(json)
# print the JSON string representation of the object
print(ScimTokenOut.to_json())

# convert the object into a dict
scim_token_out_dict = scim_token_out_instance.to_dict()
# create an instance of ScimTokenOut from a dict
scim_token_out_from_dict = ScimTokenOut.from_dict(scim_token_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


