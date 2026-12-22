# DeviceTokenOut

`POST /auth/token`: the password grant returns only the access token; the device-code and refresh grants also return its lifetime and a refresh token.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**access_token** | **string** | Signed JWT access token to send as a Bearer credential. | [default to undefined]
**token_type** | **string** | Token scheme to use in the Authorization header. | [default to undefined]
**expires_in** | **number** |  | [optional] [default to undefined]
**refresh_token** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { DeviceTokenOut } from '@neulandai/neuland-hub-sdk';

const instance: DeviceTokenOut = {
    access_token,
    token_type,
    expires_in,
    refresh_token,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
