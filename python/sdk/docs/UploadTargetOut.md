# UploadTargetOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** |  | 
**document_id** | **UUID** |  | 
**upload_url** | **str** |  | 
**deduplicated** | **bool** |  | [optional] [default to False]

## Example

```python
from neuland_hub_sdk.models.upload_target_out import UploadTargetOut

# TODO update the JSON string below
json = "{}"
# create an instance of UploadTargetOut from a JSON string
upload_target_out_instance = UploadTargetOut.from_json(json)
# print the JSON string representation of the object
print(UploadTargetOut.to_json())

# convert the object into a dict
upload_target_out_dict = upload_target_out_instance.to_dict()
# create an instance of UploadTargetOut from a dict
upload_target_out_from_dict = UploadTargetOut.from_dict(upload_target_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


