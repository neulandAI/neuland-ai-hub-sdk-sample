# UserUpdateIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**first_name** | **string** |  | [optional] [default to undefined]
**last_name** | **string** |  | [optional] [default to undefined]
**email** | **string** |  | [optional] [default to undefined]
**password** | **string** |  | [optional] [default to undefined]
**admin** | **boolean** |  | [optional] [default to undefined]
**superadmin** | **boolean** |  | [optional] [default to undefined]
**tenant_id** | **string** |  | [optional] [default to undefined]
**role_id** | **string** |  | [optional] [default to undefined]
**spaces_key_budget_usd** | [**SpacesKeyBudgetUsd1**](SpacesKeyBudgetUsd1.md) |  | [optional] [default to undefined]

## Example

```typescript
import { UserUpdateIn } from '@neulandai/neuland-hub-sdk';

const instance: UserUpdateIn = {
    first_name,
    last_name,
    email,
    password,
    admin,
    superadmin,
    tenant_id,
    role_id,
    spaces_key_budget_usd,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
