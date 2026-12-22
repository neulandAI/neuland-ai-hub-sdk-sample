# DirAgent

One agent as the service holds it, named beside the user who answers for it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**public_id** | **str** |  | 
**tenant_id** | **int** |  | 
**name** | **str** |  | 
**kind** | **str** |  | 
**host_id** | **str** |  | 
**sponsor_user_id** | **int** |  | [optional] 
**status** | **str** |  | 
**display_name** | **str** |  | 
**created_at** | **datetime** |  | 
**revoked_at** | **datetime** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.dir_agent import DirAgent

# TODO update the JSON string below
json = "{}"
# create an instance of DirAgent from a JSON string
dir_agent_instance = DirAgent.from_json(json)
# print the JSON string representation of the object
print(DirAgent.to_json())

# convert the object into a dict
dir_agent_dict = dir_agent_instance.to_dict()
# create an instance of DirAgent from a dict
dir_agent_from_dict = DirAgent.from_dict(dir_agent_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


