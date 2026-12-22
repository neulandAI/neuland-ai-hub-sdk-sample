# AssistantGroupsIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**group_ids** | **List[UUID]** |  | [optional] 
**tiers** | [**Dict[str, AssistantTierEnum]**](AssistantTierEnum.md) |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.assistant_groups_in import AssistantGroupsIn

# TODO update the JSON string below
json = "{}"
# create an instance of AssistantGroupsIn from a JSON string
assistant_groups_in_instance = AssistantGroupsIn.from_json(json)
# print the JSON string representation of the object
print(AssistantGroupsIn.to_json())

# convert the object into a dict
assistant_groups_in_dict = assistant_groups_in_instance.to_dict()
# create an instance of AssistantGroupsIn from a dict
assistant_groups_in_from_dict = AssistantGroupsIn.from_dict(assistant_groups_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


