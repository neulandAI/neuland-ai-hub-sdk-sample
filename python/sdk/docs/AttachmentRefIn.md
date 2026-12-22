# AttachmentRefIn

A file staged in the chat's workspace, as nnext's upload returned it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**filename** | **str** |  | 
**content_type** | **str** |  | 
**size_bytes** | **int** |  | 
**workspace_path** | **str** |  | 
**audience** | **str** |  | [optional] [default to 'user']

## Example

```python
from neuland_hub_sdk.models.attachment_ref_in import AttachmentRefIn

# TODO update the JSON string below
json = "{}"
# create an instance of AttachmentRefIn from a JSON string
attachment_ref_in_instance = AttachmentRefIn.from_json(json)
# print the JSON string representation of the object
print(AttachmentRefIn.to_json())

# convert the object into a dict
attachment_ref_in_dict = attachment_ref_in_instance.to_dict()
# create an instance of AttachmentRefIn from a dict
attachment_ref_in_from_dict = AttachmentRefIn.from_dict(attachment_ref_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


