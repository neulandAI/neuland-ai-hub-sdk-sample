# ScimTokenCreatedOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **string** | Public id of the token. | [default to undefined]
**hint** | **string** | Last 4 characters of the token. | [default to undefined]
**created_at** | **string** |  | [default to undefined]
**expires_at** | **string** |  | [default to undefined]
**last_used_at** | **string** |  | [default to undefined]
**revoked_at** | **string** |  | [default to undefined]
**token** | **string** | The bearer token, shown only in this response. | [default to undefined]

## Example

```typescript
import { ScimTokenCreatedOut } from '@neulandai/neuland-hub-sdk';

const instance: ScimTokenCreatedOut = {
    id,
    hint,
    created_at,
    expires_at,
    last_used_at,
    revoked_at,
    token,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
