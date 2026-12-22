# UploadTargetsOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**write_id** | **str** |  | 
**expires_at** | **datetime** |  | 
**files** | [**List[UploadTargetOut]**](UploadTargetOut.md) |  | 
**skipped** | [**List[UploadSkippedOut]**](UploadSkippedOut.md) |  | 

## Example

```python
from neuland_hub_sdk.models.upload_targets_out import UploadTargetsOut

# TODO update the JSON string below
json = "{}"
# create an instance of UploadTargetsOut from a JSON string
upload_targets_out_instance = UploadTargetsOut.from_json(json)
# print the JSON string representation of the object
print(UploadTargetsOut.to_json())

# convert the object into a dict
upload_targets_out_dict = upload_targets_out_instance.to_dict()
# create an instance of UploadTargetsOut from a dict
upload_targets_out_from_dict = UploadTargetsOut.from_dict(upload_targets_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


