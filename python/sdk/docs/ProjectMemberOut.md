# ProjectMemberOut

A membership as written: the member and the tier they now hold.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tenant_id** | **int** | Internal id of the project&#39;s tenant. | 
**project_id** | **int** | Internal id of the project. | 
**user_id** | **int** | Internal id of the member user. | 
**tier** | [**Tier**](Tier.md) | Tier the member now holds. | 
**role** | **str** | Deprecated: &#x60;OWNER&#x60; or &#x60;MEMBER&#x60; (&#x60;MEMBER&#x60; covers viewer and editor, so don&#39;t send it back). Use &#x60;tier&#x60;. | 

## Example

```python
from neuland_hub_sdk.models.project_member_out import ProjectMemberOut

# TODO update the JSON string below
json = "{}"
# create an instance of ProjectMemberOut from a JSON string
project_member_out_instance = ProjectMemberOut.from_json(json)
# print the JSON string representation of the object
print(ProjectMemberOut.to_json())

# convert the object into a dict
project_member_out_dict = project_member_out_instance.to_dict()
# create an instance of ProjectMemberOut from a dict
project_member_out_from_dict = ProjectMemberOut.from_dict(project_member_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


