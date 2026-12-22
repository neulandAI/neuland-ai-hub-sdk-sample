# SandboxNetworkRuleIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**group_id** | **UUID** |  | [optional] 
**user_id** | **UUID** |  | [optional] 
**setting** | **str** | Off excludes, on includes, unset removes the rule. | 

## Example

```python
from neuland_hub_sdk.models.sandbox_network_rule_in import SandboxNetworkRuleIn

# TODO update the JSON string below
json = "{}"
# create an instance of SandboxNetworkRuleIn from a JSON string
sandbox_network_rule_in_instance = SandboxNetworkRuleIn.from_json(json)
# print the JSON string representation of the object
print(SandboxNetworkRuleIn.to_json())

# convert the object into a dict
sandbox_network_rule_in_dict = sandbox_network_rule_in_instance.to_dict()
# create an instance of SandboxNetworkRuleIn from a dict
sandbox_network_rule_in_from_dict = SandboxNetworkRuleIn.from_dict(sandbox_network_rule_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


