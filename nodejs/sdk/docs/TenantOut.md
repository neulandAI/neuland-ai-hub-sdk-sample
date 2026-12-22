# TenantOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **number** | Unique identifier of the tenant. | [default to undefined]
**public_id** | **string** | Public, non-enumerable external identifier of the tenant. | [default to undefined]
**created_at** | **string** | UTC timestamp when the tenant was created. | [default to undefined]
**creator_user_id** | **number** |  | [optional] [default to undefined]
**name** | **string** | Internal name of the tenant. | [default to undefined]
**slug** | **string** | URL-safe unique identifier for the tenant. | [default to undefined]
**domain** | **string** |  | [optional] [default to undefined]
**domains** | **Array&lt;string | null&gt;** | All email/web domains owned by the tenant. | [optional] [default to undefined]
**parent_tenant_id** | **number** |  | [optional] [default to undefined]
**subtenants_enabled** | **boolean** | Whether this tenant may create child tenants. | [default to undefined]
**chat_runtime** | **string** | Where the tenant\&#39;s chat turns run: LangChain, or nnext Spaces. | [default to undefined]
**timezone** | **string** | Default IANA timezone for the tenant. | [default to undefined]
**locale** | **string** | Default locale for the tenant. | [default to undefined]
**tarif_id** | **number** |  | [optional] [default to undefined]
**max_users** | **number** |  | [optional] [default to undefined]
**max_projects** | **number** |  | [optional] [default to undefined]
**licenses** | **number** |  | [optional] [default to undefined]
**display_name** | **string** |  | [optional] [default to undefined]
**motto** | **string** |  | [optional] [default to undefined]
**logo_url** | **string** |  | [optional] [default to undefined]
**square_logo_url** | **string** |  | [optional] [default to undefined]
**favicon_url** | **string** |  | [optional] [default to undefined]
**chat_square_logo_url** | **string** |  | [optional] [default to undefined]
**primary_color** | **string** |  | [optional] [default to undefined]
**secondary_color** | **string** |  | [optional] [default to undefined]
**theme** | **string** |  | [optional] [default to undefined]
**storage_limit_gb** | **number** |  | [optional] [default to undefined]
**api_rate_limit** | **number** |  | [optional] [default to undefined]
**state** | **string** |  | [optional] [default to undefined]
**upstream_tenant_id** | **string** |  | [optional] [default to undefined]
**upstream_oidc_issuer** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { TenantOut } from '@neulandai/neuland-hub-sdk';

const instance: TenantOut = {
    id,
    public_id,
    created_at,
    creator_user_id,
    name,
    slug,
    domain,
    domains,
    parent_tenant_id,
    subtenants_enabled,
    chat_runtime,
    timezone,
    locale,
    tarif_id,
    max_users,
    max_projects,
    licenses,
    display_name,
    motto,
    logo_url,
    square_logo_url,
    favicon_url,
    chat_square_logo_url,
    primary_color,
    secondary_color,
    theme,
    storage_limit_gb,
    api_rate_limit,
    state,
    upstream_tenant_id,
    upstream_oidc_issuer,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
