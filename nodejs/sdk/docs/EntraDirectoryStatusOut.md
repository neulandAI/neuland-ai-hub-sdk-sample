# EntraDirectoryStatusOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**connection_id** | **string** | Public id of the SSO connection. | [default to undefined]
**name** | **string** | Label of the SSO connection. | [default to undefined]
**status** | **string** | &#x60;consent_required&#x60;: the directory has not granted the application permission Group.Read.All; &#x60;unavailable&#x60;: Microsoft could not be reached or the connection has no client secret. | [default to undefined]

## Example

```typescript
import { EntraDirectoryStatusOut } from '@neulandai/neuland-hub-sdk';

const instance: EntraDirectoryStatusOut = {
    connection_id,
    name,
    status,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
