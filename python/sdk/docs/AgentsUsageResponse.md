# AgentsUsageResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**month** | **str** |  | 
**agents** | [**List[AgentUsage]**](AgentUsage.md) | Most runs first. | 

## Example

```python
from neuland_hub_sdk.models.agents_usage_response import AgentsUsageResponse

# TODO update the JSON string below
json = "{}"
# create an instance of AgentsUsageResponse from a JSON string
agents_usage_response_instance = AgentsUsageResponse.from_json(json)
# print the JSON string representation of the object
print(AgentsUsageResponse.to_json())

# convert the object into a dict
agents_usage_response_dict = agents_usage_response_instance.to_dict()
# create an instance of AgentsUsageResponse from a dict
agents_usage_response_from_dict = AgentsUsageResponse.from_dict(agents_usage_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


