# LibraryFolder


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **string** | UTC timestamp when the record was created. | [optional] [default to undefined]
**updated_at** | **string** | UTC timestamp when the record was last updated. | [optional] [default to undefined]
**id** | **number** |  | [optional] [default to undefined]
**public_id** | **string** | Public, non-enumerable external identifier for the folder. | [optional] [default to undefined]
**tenant_id** | **number** | ID of the tenant the folder belongs to. | [default to undefined]
**creator_user_id** | **number** | ID of the user who created the folder; only they change it. | [default to undefined]
**name** | **string** | Name of the folder. | [default to undefined]
**is_public** | **boolean** | Whether everyone in the tenant sees the folder. | [optional] [default to false]

## Example

```typescript
import { LibraryFolder } from '@neulandai/neuland-hub-sdk';

const instance: LibraryFolder = {
    created_at,
    updated_at,
    id,
    public_id,
    tenant_id,
    creator_user_id,
    name,
    is_public,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
