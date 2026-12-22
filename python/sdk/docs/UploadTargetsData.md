# UploadTargetsData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**session_id** | **UUID** |  | 
**files** | [**List[UploadFileSpec]**](UploadFileSpec.md) |  | 
**project_id** | **UUID** |  | [optional] 
**chat_id** | **UUID** |  | [optional] 
**assistant_id** | **UUID** |  | [optional] 
**message_id** | **UUID** |  | [optional] 
**library_id** | **UUID** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.upload_targets_data import UploadTargetsData

# TODO update the JSON string below
json = "{}"
# create an instance of UploadTargetsData from a JSON string
upload_targets_data_instance = UploadTargetsData.from_json(json)
# print the JSON string representation of the object
print(UploadTargetsData.to_json())

# convert the object into a dict
upload_targets_data_dict = upload_targets_data_instance.to_dict()
# create an instance of UploadTargetsData from a dict
upload_targets_data_from_dict = UploadTargetsData.from_dict(upload_targets_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


