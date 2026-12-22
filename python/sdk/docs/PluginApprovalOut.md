# PluginApprovalOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tool_id** | **UUID** |  | 
**approval** | **str** |  | 

## Example

```python
from neuland_hub_sdk.models.plugin_approval_out import PluginApprovalOut

# TODO update the JSON string below
json = "{}"
# create an instance of PluginApprovalOut from a JSON string
plugin_approval_out_instance = PluginApprovalOut.from_json(json)
# print the JSON string representation of the object
print(PluginApprovalOut.to_json())

# convert the object into a dict
plugin_approval_out_dict = plugin_approval_out_instance.to_dict()
# create an instance of PluginApprovalOut from a dict
plugin_approval_out_from_dict = PluginApprovalOut.from_dict(plugin_approval_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


