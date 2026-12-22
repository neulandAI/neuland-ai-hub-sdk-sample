# VersionBody

`space_id` is the chat a playbook's new version comes from: the Routine keeps it as its source once nnext took the version.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**document** | **str** |  | 
**format** | **str** |  | [optional] 
**space_id** | **str** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.version_body import VersionBody

# TODO update the JSON string below
json = "{}"
# create an instance of VersionBody from a JSON string
version_body_instance = VersionBody.from_json(json)
# print the JSON string representation of the object
print(VersionBody.to_json())

# convert the object into a dict
version_body_dict = version_body_instance.to_dict()
# create an instance of VersionBody from a dict
version_body_from_dict = VersionBody.from_dict(version_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


