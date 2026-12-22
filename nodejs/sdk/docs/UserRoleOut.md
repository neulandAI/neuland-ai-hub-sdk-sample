# UserRoleOut

A role the current user holds (shown on their profile).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**public_id** | **string** | Public id of the role. | [default to undefined]
**key** | **string** | Stable role key. | [default to undefined]
**name** | **string** | Human-readable role name. | [default to undefined]
**is_system** | **boolean** | Whether the role is built in. | [default to undefined]
**is_default** | **boolean** | Whether new members of the tenant get this role. | [default to undefined]

## Example

```typescript
import { UserRoleOut } from '@neulandai/neuland-hub-sdk';

const instance: UserRoleOut = {
    public_id,
    key,
    name,
    is_system,
    is_default,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
