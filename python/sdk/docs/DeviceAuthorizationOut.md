# DeviceAuthorizationOut

RFC 8628 §3.2 device authorization response.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**device_code** | **str** | Secret the client polls &#x60;POST /auth/token&#x60; with. Never shown. | 
**user_code** | **str** | Code the person confirms on the approval page. | 
**verification_uri** | **str** | The approval page, &#x60;/device&#x60; on the web app. | 
**verification_uri_complete** | **str** | The approval page with the user code filled in. | 
**expires_in** | **int** | Seconds until the grant expires. | 
**interval** | **int** | Seconds to wait between polls. | 

## Example

```python
from neuland_hub_sdk.models.device_authorization_out import DeviceAuthorizationOut

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceAuthorizationOut from a JSON string
device_authorization_out_instance = DeviceAuthorizationOut.from_json(json)
# print the JSON string representation of the object
print(DeviceAuthorizationOut.to_json())

# convert the object into a dict
device_authorization_out_dict = device_authorization_out_instance.to_dict()
# create an instance of DeviceAuthorizationOut from a dict
device_authorization_out_from_dict = DeviceAuthorizationOut.from_dict(device_authorization_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


