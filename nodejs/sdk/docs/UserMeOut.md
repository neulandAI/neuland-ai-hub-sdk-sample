# UserMeOut

The current user\'s own profile (/users/me), extended with the effective feature-flag map for their tenant and their roles. Kept separate from ``UserOut`` so list endpoints don\'t resolve flags or roles per row.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **number** | Unique identifier of the user. | [default to undefined]
**public_id** | **string** | Public, non-enumerable external identifier of the user. | [default to undefined]
**created_at** | **string** | UTC timestamp when the user was created. | [default to undefined]
**email** | **string** | Current confirmed email address. | [default to undefined]
**email_confirmed** | **boolean** | Whether the email address has been confirmed. | [default to undefined]
**pending_email** | **string** |  | [optional] [default to undefined]
**name** | **string** |  | [optional] [default to undefined]
**first_name** | **string** |  | [optional] [default to undefined]
**last_name** | **string** |  | [optional] [default to undefined]
**admin** | **boolean** | Whether the user has tenant administrator privileges. | [optional] [default to false]
**superadmin** | **boolean** |  | [optional] [default to undefined]
**active** | **boolean** | Whether the account is active and can authenticate. | [default to undefined]
**spaces_key_budget_usd** | **string** |  | [optional] [default to undefined]
**tenant_id** | **number** |  | [optional] [default to undefined]
**tenant_public_id** | **string** |  | [optional] [default to undefined]
**permissions** | **Array&lt;string&gt;** | Effective permission keys the user holds, including those granted through group membership. | [optional] [default to undefined]
**features** | **{ [key: string]: boolean | null; }** | Effective feature-flag values for the user\&#39;s tenant. | [optional] [default to undefined]
**roles** | [**Array&lt;UserRoleOut&gt;**](UserRoleOut.md) | Roles the user holds in their tenant, directly or through a group; &#x60;permissions&#x60; is what they add up to. Readable without VIEW_ROLES. | [optional] [default to undefined]

## Example

```typescript
import { UserMeOut } from '@neulandai/neuland-hub-sdk';

const instance: UserMeOut = {
    id,
    public_id,
    created_at,
    email,
    email_confirmed,
    pending_email,
    name,
    first_name,
    last_name,
    admin,
    superadmin,
    active,
    spaces_key_budget_usd,
    tenant_id,
    tenant_public_id,
    permissions,
    features,
    roles,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
