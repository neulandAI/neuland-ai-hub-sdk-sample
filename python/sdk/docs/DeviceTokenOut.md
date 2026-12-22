# DeviceTokenOut

`POST /auth/token`: the password grant returns only the access token; the device-code and refresh grants also return its lifetime and a refresh token.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**access_token** | **str** | Signed JWT access token to send as a Bearer credential. | 
**token_type** | **str** | Token scheme to use in the Authorization header. | 
**expires_in** | **int** |  | [optional] 
**refresh_token** | **str** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.device_token_out import DeviceTokenOut

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceTokenOut from a JSON string
device_token_out_instance = DeviceTokenOut.from_json(json)
# print the JSON string representation of the object
print(DeviceTokenOut.to_json())

# convert the object into a dict
device_token_out_dict = device_token_out_instance.to_dict()
# create an instance of DeviceTokenOut from a dict
device_token_out_from_dict = DeviceTokenOut.from_dict(device_token_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


