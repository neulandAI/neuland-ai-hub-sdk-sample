# DocumentCopyOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**copies** | [**List[DocumentCopied]**](DocumentCopied.md) |  | 
**skipped** | [**List[DocumentCopySkipped]**](DocumentCopySkipped.md) |  | 

## Example

```python
from neuland_hub_sdk.models.document_copy_out import DocumentCopyOut

# TODO update the JSON string below
json = "{}"
# create an instance of DocumentCopyOut from a JSON string
document_copy_out_instance = DocumentCopyOut.from_json(json)
# print the JSON string representation of the object
print(DocumentCopyOut.to_json())

# convert the object into a dict
document_copy_out_dict = document_copy_out_instance.to_dict()
# create an instance of DocumentCopyOut from a dict
document_copy_out_from_dict = DocumentCopyOut.from_dict(document_copy_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


