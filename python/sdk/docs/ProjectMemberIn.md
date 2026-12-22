# ProjectMemberIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_id** | **UUID** | Public id of the user to add to the project. | 
**tier** | [**Tier**](Tier.md) | Tier to grant: one of &#x60;viewer&#x60;, &#x60;editor&#x60;. | 
**role** | **str** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.project_member_in import ProjectMemberIn

# TODO update the JSON string below
json = "{}"
# create an instance of ProjectMemberIn from a JSON string
project_member_in_instance = ProjectMemberIn.from_json(json)
# print the JSON string representation of the object
print(ProjectMemberIn.to_json())

# convert the object into a dict
project_member_in_dict = project_member_in_instance.to_dict()
# create an instance of ProjectMemberIn from a dict
project_member_in_from_dict = ProjectMemberIn.from_dict(project_member_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


