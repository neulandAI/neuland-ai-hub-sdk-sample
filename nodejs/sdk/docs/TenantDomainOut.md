# TenantDomainOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**domain** | **string** |  | [default to undefined]
**status** | **string** | &#x60;lapsed&#x60;: the TXT record failed repeated nightly checks; the domain becomes unverified 14 days after &#x60;lapsed_at&#x60;. | [default to undefined]
**verified_at** | **string** |  | [default to undefined]
**verified_via** | **string** |  | [default to undefined]
**check_failures** | **number** | Consecutive failed nightly re-checks. | [default to undefined]
**last_checked_at** | **string** |  | [default to undefined]
**lapsed_at** | **string** |  | [default to undefined]
**record_name** | **string** | DNS name to publish the TXT record at. | [default to undefined]
**record_value** | **string** | TXT value proving ownership. | [default to undefined]

## Example

```typescript
import { TenantDomainOut } from '@neulandai/neuland-hub-sdk';

const instance: TenantDomainOut = {
    domain,
    status,
    verified_at,
    verified_via,
    check_failures,
    last_checked_at,
    lapsed_at,
    record_name,
    record_value,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
