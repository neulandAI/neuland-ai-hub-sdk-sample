# UploadCompleteData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**drop_missing** | **bool** |  | [optional] [default to False]

## Example

```python
from neuland_hub_sdk.models.upload_complete_data import UploadCompleteData

# TODO update the JSON string below
json = "{}"
# create an instance of UploadCompleteData from a JSON string
upload_complete_data_instance = UploadCompleteData.from_json(json)
# print the JSON string representation of the object
print(UploadCompleteData.to_json())

# convert the object into a dict
upload_complete_data_dict = upload_complete_data_instance.to_dict()
# create an instance of UploadCompleteData from a dict
upload_complete_data_from_dict = UploadCompleteData.from_dict(upload_complete_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


