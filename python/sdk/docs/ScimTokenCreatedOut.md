# ScimTokenCreatedOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | Public id of the token. | 
**hint** | **str** | Last 4 characters of the token. | 
**created_at** | **datetime** |  | 
**expires_at** | **datetime** |  | 
**last_used_at** | **datetime** |  | 
**revoked_at** | **datetime** |  | 
**token** | **str** | The bearer token, shown only in this response. | 

## Example

```python
from neuland_hub_sdk.models.scim_token_created_out import ScimTokenCreatedOut

# TODO update the JSON string below
json = "{}"
# create an instance of ScimTokenCreatedOut from a JSON string
scim_token_created_out_instance = ScimTokenCreatedOut.from_json(json)
# print the JSON string representation of the object
print(ScimTokenCreatedOut.to_json())

# convert the object into a dict
scim_token_created_out_dict = scim_token_created_out_instance.to_dict()
# create an instance of ScimTokenCreatedOut from a dict
scim_token_created_out_from_dict = ScimTokenCreatedOut.from_dict(scim_token_created_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


