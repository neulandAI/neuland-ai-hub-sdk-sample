# SandboxNetworkRuleRow


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | **str** | Whose rule it is. | 
**public_id** | **UUID** | Public id of the group or the person. | 
**name** | **str** | Name of the group or the person. | 
**setting** | **str** | The rule. | 

## Example

```python
from neuland_hub_sdk.models.sandbox_network_rule_row import SandboxNetworkRuleRow

# TODO update the JSON string below
json = "{}"
# create an instance of SandboxNetworkRuleRow from a JSON string
sandbox_network_rule_row_instance = SandboxNetworkRuleRow.from_json(json)
# print the JSON string representation of the object
print(SandboxNetworkRuleRow.to_json())

# convert the object into a dict
sandbox_network_rule_row_dict = sandbox_network_rule_row_instance.to_dict()
# create an instance of SandboxNetworkRuleRow from a dict
sandbox_network_rule_row_from_dict = SandboxNetworkRuleRow.from_dict(sandbox_network_rule_row_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


