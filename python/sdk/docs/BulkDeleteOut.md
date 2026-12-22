# BulkDeleteOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accepted** | **int** |  | 
**synced** | **List[UUID]** |  | [optional] [default to []]

## Example

```python
from neuland_hub_sdk.models.bulk_delete_out import BulkDeleteOut

# TODO update the JSON string below
json = "{}"
# create an instance of BulkDeleteOut from a JSON string
bulk_delete_out_instance = BulkDeleteOut.from_json(json)
# print the JSON string representation of the object
print(BulkDeleteOut.to_json())

# convert the object into a dict
bulk_delete_out_dict = bulk_delete_out_instance.to_dict()
# create an instance of BulkDeleteOut from a dict
bulk_delete_out_from_dict = BulkDeleteOut.from_dict(bulk_delete_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


