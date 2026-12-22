# MemberOut

One direct membership, with its provenance and the hub's own ids.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**subject_type** | **str** |  | 
**subject_id** | **UUID** |  | 
**subject_internal_id** | **int** |  | 
**display_name** | **str** |  | [optional] 
**active** | **bool** |  | [optional] 
**tier** | **str** |  | 
**granted_by** | **UUID** |  | 
**created_at** | **str** |  | 

## Example

```python
from neuland_hub_sdk.models.member_out import MemberOut

# TODO update the JSON string below
json = "{}"
# create an instance of MemberOut from a JSON string
member_out_instance = MemberOut.from_json(json)
# print the JSON string representation of the object
print(MemberOut.to_json())

# convert the object into a dict
member_out_dict = member_out_instance.to_dict()
# create an instance of MemberOut from a dict
member_out_from_dict = MemberOut.from_dict(member_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


