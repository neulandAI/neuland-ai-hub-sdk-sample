# DocumentCopySkipped


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**document_id** | **UUID** | Public id of the document left out. | 
**reason** | [**CopySkipReason**](CopySkipReason.md) | &#x60;not_found&#x60;: none the caller may open has this id. &#x60;not_ready&#x60;: still uploading or importing. &#x60;failed&#x60;: it could not be processed. &#x60;replaced&#x60;: a newer upload took its place. &#x60;file_missing&#x60;: its stored file is gone. &#x60;unsafe_path&#x60;: its name cannot be stored. &#x60;media_requires_chat&#x60;: only a chat takes this image or video. &#x60;unavailable&#x60;: its bytes cannot be copied on this tenant. | 

## Example

```python
from neuland_hub_sdk.models.document_copy_skipped import DocumentCopySkipped

# TODO update the JSON string below
json = "{}"
# create an instance of DocumentCopySkipped from a JSON string
document_copy_skipped_instance = DocumentCopySkipped.from_json(json)
# print the JSON string representation of the object
print(DocumentCopySkipped.to_json())

# convert the object into a dict
document_copy_skipped_dict = document_copy_skipped_instance.to_dict()
# create an instance of DocumentCopySkipped from a dict
document_copy_skipped_from_dict = DocumentCopySkipped.from_dict(document_copy_skipped_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


