# ActivateBody

`space_id` is the chat's space the file was activated from; `legacy_workflow_id` is the public id of the legacy workflow the Routine replaces; `agent_id` the named agent a playbook is activated onto, which nnext requires of one; `settings` the values its `settings.<key>` names, which nnext reads at activation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**document** | **str** |  | 
**format** | **str** |  | [optional] 
**space_id** | **str** |  | [optional] 
**legacy_workflow_id** | **UUID** |  | [optional] 
**agent_id** | **str** |  | [optional] 
**settings** | **Dict[str, object]** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.activate_body import ActivateBody

# TODO update the JSON string below
json = "{}"
# create an instance of ActivateBody from a JSON string
activate_body_instance = ActivateBody.from_json(json)
# print the JSON string representation of the object
print(ActivateBody.to_json())

# convert the object into a dict
activate_body_dict = activate_body_instance.to_dict()
# create an instance of ActivateBody from a dict
activate_body_from_dict = ActivateBody.from_dict(activate_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


