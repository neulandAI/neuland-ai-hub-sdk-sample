# GrantOut

A grant stored on an object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**subject_type** | **str** | One of user / group / tenant. | 
**subject_id** | **UUID** |  | 
**object_type** | **str** |  | 
**object_id** | **str** |  | 
**role** | **str** |  | 

## Example

```python
from neuland_hub_sdk.models.grant_out import GrantOut

# TODO update the JSON string below
json = "{}"
# create an instance of GrantOut from a JSON string
grant_out_instance = GrantOut.from_json(json)
# print the JSON string representation of the object
print(GrantOut.to_json())

# convert the object into a dict
grant_out_dict = grant_out_instance.to_dict()
# create an instance of GrantOut from a dict
grant_out_from_dict = GrantOut.from_dict(grant_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


