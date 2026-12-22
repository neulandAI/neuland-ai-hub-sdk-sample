# EntraDirectoryStatusOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**connection_id** | **UUID** | Public id of the SSO connection. | 
**name** | **str** | Label of the SSO connection. | 
**status** | **str** | &#x60;consent_required&#x60;: the directory has not granted the application permission Group.Read.All; &#x60;unavailable&#x60;: Microsoft could not be reached or the connection has no client secret. | 

## Example

```python
from neuland_hub_sdk.models.entra_directory_status_out import EntraDirectoryStatusOut

# TODO update the JSON string below
json = "{}"
# create an instance of EntraDirectoryStatusOut from a JSON string
entra_directory_status_out_instance = EntraDirectoryStatusOut.from_json(json)
# print the JSON string representation of the object
print(EntraDirectoryStatusOut.to_json())

# convert the object into a dict
entra_directory_status_out_dict = entra_directory_status_out_instance.to_dict()
# create an instance of EntraDirectoryStatusOut from a dict
entra_directory_status_out_from_dict = EntraDirectoryStatusOut.from_dict(entra_directory_status_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


