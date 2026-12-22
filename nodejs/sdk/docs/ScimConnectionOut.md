# ScimConnectionOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **string** | Public id of the connection. | [default to undefined]
**name** | **string** |  | [default to undefined]
**sso_connection_id** | **string** |  | [default to undefined]
**enabled** | **boolean** |  | [default to undefined]
**scim_base_url** | **string** | The URL to enter at the IdP. | [default to undefined]
**tokens** | [**Array&lt;ScimTokenOut&gt;**](ScimTokenOut.md) |  | [default to undefined]

## Example

```typescript
import { ScimConnectionOut } from '@neulandai/neuland-hub-sdk';

const instance: ScimConnectionOut = {
    id,
    name,
    sso_connection_id,
    enabled,
    scim_base_url,
    tokens,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
