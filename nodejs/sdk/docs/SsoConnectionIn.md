# SsoConnectionIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **string** |  | [default to undefined]
**provider_key** | [**OAuth2ProviderEnum**](OAuth2ProviderEnum.md) | &#x60;azure-entra&#x60; or &#x60;keycloak&#x60;. | [default to undefined]
**issuer** | **string** | Issuer the IdP\&#39;s tokens carry, an https URL; for Entra &#x60;https://login.microsoftonline.com/&lt;directory id&gt;/v2.0&#x60;. Immutable. | [default to undefined]
**client_id** | **string** |  | [optional] [default to undefined]
**client_secret** | **string** |  | [optional] [default to undefined]
**status** | **string** |  | [optional] [default to undefined]
**enabled** | **boolean** | Deprecated: use &#x60;status&#x60;. Platform operators only. | [optional] [default to true]
**jit_provisioning** | **boolean** | A first login through it creates the Hub user; false refuses people without an account (&#x60;sso_user_not_provisioned&#x60;). | [optional] [default to true]
**domains** | **Array&lt;string&gt;** | The tenant\&#39;s email domains whose users sign in through this connection; a tenant admin may link verified domains only. | [optional] [default to undefined]

## Example

```typescript
import { SsoConnectionIn } from '@neulandai/neuland-hub-sdk';

const instance: SsoConnectionIn = {
    name,
    provider_key,
    issuer,
    client_id,
    client_secret,
    status,
    enabled,
    jit_provisioning,
    domains,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
