# UploadFileSpec


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** |  | 
**size** | **int** |  | 
**content_type** | **str** |  | [optional] 
**sha256** | **str** |  | [optional] 
**last_modified** | **float** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.upload_file_spec import UploadFileSpec

# TODO update the JSON string below
json = "{}"
# create an instance of UploadFileSpec from a JSON string
upload_file_spec_instance = UploadFileSpec.from_json(json)
# print the JSON string representation of the object
print(UploadFileSpec.to_json())

# convert the object into a dict
upload_file_spec_dict = upload_file_spec_instance.to_dict()
# create an instance of UploadFileSpec from a dict
upload_file_spec_from_dict = UploadFileSpec.from_dict(upload_file_spec_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


