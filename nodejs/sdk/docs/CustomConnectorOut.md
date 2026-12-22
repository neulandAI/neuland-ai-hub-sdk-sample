# CustomConnectorOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **number** | Internal id, as the role grant lists key it. | [default to undefined]
**public_id** | **string** |  | [default to undefined]
**connector_id** | **string** |  | [default to undefined]
**name** | **string** |  | [default to undefined]
**description** | **string** |  | [default to undefined]
**url** | **string** |  | [default to undefined]
**enabled** | **boolean** | Switched on for, and usable by, the caller. | [default to undefined]
**approval** | **string** |  | [default to undefined]
**header_names** | **Array&lt;string&gt;** |  | [default to undefined]
**owner** | **string** |  | [default to undefined]
**auth_mode** | **string** |  | [default to undefined]
**send_identity** | **boolean** |  | [optional] [default to undefined]
**signed_in** | **boolean** | The caller has a stored sign-in. | [default to undefined]
**usable** | **boolean** | The caller may use it in chat; false for an organisation MCP an admin manages but is outside the audience of. | [default to undefined]
**can_manage** | **boolean** |  | [default to undefined]
**can_trust** | **boolean** | The caller may manage it and holds &#x60;TRUST_CUSTOM_MCP&#x60;. | [default to undefined]
**trusted** | **boolean** | Tools the server marks read-only run without approval. | [default to undefined]

## Example

```typescript
import { CustomConnectorOut } from '@neulandai/neuland-hub-sdk';

const instance: CustomConnectorOut = {
    id,
    public_id,
    connector_id,
    name,
    description,
    url,
    enabled,
    approval,
    header_names,
    owner,
    auth_mode,
    send_identity,
    signed_in,
    usable,
    can_manage,
    can_trust,
    trusted,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
