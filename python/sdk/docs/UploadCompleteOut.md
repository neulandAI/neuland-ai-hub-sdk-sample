# UploadCompleteOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**write_id** | **str** |  | 
**job_id** | **str** |  | 
**documents** | **int** |  | 
**dropped** | [**List[UploadSkippedOut]**](UploadSkippedOut.md) |  | [optional] [default to []]

## Example

```python
from neuland_hub_sdk.models.upload_complete_out import UploadCompleteOut

# TODO update the JSON string below
json = "{}"
# create an instance of UploadCompleteOut from a JSON string
upload_complete_out_instance = UploadCompleteOut.from_json(json)
# print the JSON string representation of the object
print(UploadCompleteOut.to_json())

# convert the object into a dict
upload_complete_out_dict = upload_complete_out_instance.to_dict()
# create an instance of UploadCompleteOut from a dict
upload_complete_out_from_dict = UploadCompleteOut.from_dict(upload_complete_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


