# DeviceAuthorizationOut

RFC 8628 §3.2 device authorization response.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**device_code** | **string** | Secret the client polls &#x60;POST /auth/token&#x60; with. Never shown. | [default to undefined]
**user_code** | **string** | Code the person confirms on the approval page. | [default to undefined]
**verification_uri** | **string** | The approval page, &#x60;/device&#x60; on the web app. | [default to undefined]
**verification_uri_complete** | **string** | The approval page with the user code filled in. | [default to undefined]
**expires_in** | **number** | Seconds until the grant expires. | [default to undefined]
**interval** | **number** | Seconds to wait between polls. | [default to undefined]

## Example

```typescript
import { DeviceAuthorizationOut } from '@neulandai/neuland-hub-sdk';

const instance: DeviceAuthorizationOut = {
    device_code,
    user_code,
    verification_uri,
    verification_uri_complete,
    expires_in,
    interval,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
