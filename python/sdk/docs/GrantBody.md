# GrantBody


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**grantee_type** | **str** |  | 
**shared_version_id** | **str** |  | [optional] 
**role** | **str** |  | [optional] [default to 'viewer']

## Example

```python
from neuland_hub_sdk.models.grant_body import GrantBody

# TODO update the JSON string below
json = "{}"
# create an instance of GrantBody from a JSON string
grant_body_instance = GrantBody.from_json(json)
# print the JSON string representation of the object
print(GrantBody.to_json())

# convert the object into a dict
grant_body_dict = grant_body_instance.to_dict()
# create an instance of GrantBody from a dict
grant_body_from_dict = GrantBody.from_dict(grant_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


