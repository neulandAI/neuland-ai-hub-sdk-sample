# AssistantMembersIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_ids** | **List[UUID]** | Public ids of the users to add or remove as members. | 
**tier** | [**AssistantTierEnum**](AssistantTierEnum.md) |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.assistant_members_in import AssistantMembersIn

# TODO update the JSON string below
json = "{}"
# create an instance of AssistantMembersIn from a JSON string
assistant_members_in_instance = AssistantMembersIn.from_json(json)
# print the JSON string representation of the object
print(AssistantMembersIn.to_json())

# convert the object into a dict
assistant_members_in_dict = assistant_members_in_instance.to_dict()
# create an instance of AssistantMembersIn from a dict
assistant_members_in_from_dict = AssistantMembersIn.from_dict(assistant_members_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


