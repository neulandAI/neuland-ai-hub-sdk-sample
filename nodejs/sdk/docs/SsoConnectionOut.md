# SsoConnectionOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **string** | Public id of the connection. | [default to undefined]
**name** | **string** |  | [default to undefined]
**provider_key** | [**OAuth2ProviderEnum**](OAuth2ProviderEnum.md) |  | [default to undefined]
**issuer** | **string** |  | [default to undefined]
**client_id** | **string** |  | [default to undefined]
**has_client_secret** | **boolean** |  | [default to undefined]
**status** | **string** |  | [default to undefined]
**enabled** | **boolean** | Deprecated: &#x60;status&#x60; is &#x60;active&#x60;. | [default to undefined]
**jit_provisioning** | **boolean** |  | [default to undefined]
**domains** | **Array&lt;string&gt;** |  | [default to undefined]
**linked_domains** | [**Array&lt;SsoLinkedDomainOut&gt;**](SsoLinkedDomainOut.md) | The linked domains with their verification status. | [default to undefined]
**redirect_uri** | **string** |  | [default to undefined]
**created_at** | **string** |  | [default to undefined]
**updated_at** | **string** |  | [default to undefined]
**last_test_succeeded_at** | **string** |  | [default to undefined]
**last_login_at** | **string** |  | [default to undefined]
**last_error_code** | **string** |  | [default to undefined]
**last_error_message** | **string** |  | [default to undefined]
**last_error_at** | **string** |  | [default to undefined]
**sessions_ended** | **number** |  | [optional] [default to undefined]

## Example

```typescript
import { SsoConnectionOut } from '@neulandai/neuland-hub-sdk';

const instance: SsoConnectionOut = {
    id,
    name,
    provider_key,
    issuer,
    client_id,
    has_client_secret,
    status,
    enabled,
    jit_provisioning,
    domains,
    linked_domains,
    redirect_uri,
    created_at,
    updated_at,
    last_test_succeeded_at,
    last_login_at,
    last_error_code,
    last_error_message,
    last_error_at,
    sessions_ended,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
