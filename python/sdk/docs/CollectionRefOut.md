# CollectionRefOut

A collection the caller may read, as the chat mention picker needs it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**collection_id** | **str** |  | 
**name** | **str** |  | 
**kind** | **str** |  | [optional] [default to 'other']

## Example

```python
from neuland_hub_sdk.models.collection_ref_out import CollectionRefOut

# TODO update the JSON string below
json = "{}"
# create an instance of CollectionRefOut from a JSON string
collection_ref_out_instance = CollectionRefOut.from_json(json)
# print the JSON string representation of the object
print(CollectionRefOut.to_json())

# convert the object into a dict
collection_ref_out_dict = collection_ref_out_instance.to_dict()
# create an instance of CollectionRefOut from a dict
collection_ref_out_from_dict = CollectionRefOut.from_dict(collection_ref_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


