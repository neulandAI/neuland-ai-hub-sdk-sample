# DocumentCopyIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**document_ids** | **List[UUID]** | Public ids of the documents to copy. | 
**assistant_id** | **UUID** |  | [optional] 
**project_id** | **UUID** |  | [optional] 
**library_id** | **UUID** |  | [optional] 
**chat_id** | **UUID** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.document_copy_in import DocumentCopyIn

# TODO update the JSON string below
json = "{}"
# create an instance of DocumentCopyIn from a JSON string
document_copy_in_instance = DocumentCopyIn.from_json(json)
# print the JSON string representation of the object
print(DocumentCopyIn.to_json())

# convert the object into a dict
document_copy_in_dict = document_copy_in_instance.to_dict()
# create an instance of DocumentCopyIn from a dict
document_copy_in_from_dict = DocumentCopyIn.from_dict(document_copy_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


