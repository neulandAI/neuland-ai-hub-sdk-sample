# DocumentCopied


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source_id** | **UUID** | Public id of the document copied. | 
**document** | [**Document**](Document.md) | The copy, the caller&#39;s own document. | 

## Example

```python
from neuland_hub_sdk.models.document_copied import DocumentCopied

# TODO update the JSON string below
json = "{}"
# create an instance of DocumentCopied from a JSON string
document_copied_instance = DocumentCopied.from_json(json)
# print the JSON string representation of the object
print(DocumentCopied.to_json())

# convert the object into a dict
document_copied_dict = document_copied_instance.to_dict()
# create an instance of DocumentCopied from a dict
document_copied_from_dict = DocumentCopied.from_dict(document_copied_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


