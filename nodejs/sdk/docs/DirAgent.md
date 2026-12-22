# DirAgent

One agent as the service holds it, named beside the user who answers for it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**public_id** | **string** |  | [default to undefined]
**tenant_id** | **number** |  | [default to undefined]
**name** | **string** |  | [default to undefined]
**kind** | **string** |  | [default to undefined]
**host_id** | **string** |  | [default to undefined]
**sponsor_user_id** | **number** |  | [optional] [default to undefined]
**status** | **string** |  | [default to undefined]
**display_name** | **string** |  | [default to undefined]
**created_at** | **string** |  | [default to undefined]
**revoked_at** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { DirAgent } from '@neulandai/neuland-hub-sdk';

const instance: DirAgent = {
    public_id,
    tenant_id,
    name,
    kind,
    host_id,
    sponsor_user_id,
    status,
    display_name,
    created_at,
    revoked_at,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
