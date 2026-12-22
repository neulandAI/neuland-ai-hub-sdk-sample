# AgentUsage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**public_id** | **UUID** | Public id of the agent. | 
**name** | **str** |  | 
**source** | **str** | marketplace: installed from the catalog. tenant: shared with the whole tenant. personal: your own. shared: shared with you. | 
**tags** | **List[str]** | Tenant tags on the agent. | 
**runs** | **int** | Conversations with the agent that had usage in the month. | 
**messages** | **int** | Messages you sent to the agent. | 
**cost** | **float** |  | 

## Example

```python
from neuland_hub_sdk.models.agent_usage import AgentUsage

# TODO update the JSON string below
json = "{}"
# create an instance of AgentUsage from a JSON string
agent_usage_instance = AgentUsage.from_json(json)
# print the JSON string representation of the object
print(AgentUsage.to_json())

# convert the object into a dict
agent_usage_dict = agent_usage_instance.to_dict()
# create an instance of AgentUsage from a dict
agent_usage_from_dict = AgentUsage.from_dict(agent_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


