# ConnectorStatusOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**connector_id** | **number** | Internal id of the connector (deprecated; use connector_public_id). | [default to undefined]
**connector_public_id** | **string** | Public id of the connector. Use it for the consent, credential, and config endpoints (which are keyed by public id). | [default to undefined]
**name** | **string** | Human-readable connector name. | [default to undefined]
**auth_type** | [**ConnectorAuthType**](ConnectorAuthType.md) | Authentication mechanism the connector uses. | [default to undefined]
**connected** | **boolean** | Whether the caller can use the connector: all required config is present and consent covers at least one capability. A partial grant is connected while &#x60;needs_consent&#x60; is still true. | [default to undefined]
**needs_consent** | **boolean** | OAuth authorization is required before the connector can be used. | [default to undefined]
**needs_config** | **boolean** | An admin credential template part is required but not yet set, or the tenant has no OAuth client for the connector\&#39;s provider. | [default to undefined]
**needs_oauth_client** | **boolean** | The tenant has no OAuth client for the connector\&#39;s provider, which a superadmin sets up; &#x60;needs_config&#x60; is true as well. | [optional] [default to false]
**needs_user_config** | **boolean** | A per-user credential template part is required but not yet set. | [default to undefined]
**has_admin_config** | **boolean** | The connector has an admin-managed credential part. | [default to undefined]
**can_disconnect** | **boolean** | The caller has a per-user part to remove (OAuth consent or per-user credential). | [default to undefined]
**missing_caps** | **Array&lt;string | null&gt;** | Capabilities not yet granted; empty unless consent is needed. | [default to undefined]
**granted_caps** | **Array&lt;string | null&gt;** | Capabilities the caller\&#39;s consent covers; on a partial grant &#x60;connected&#x60; and &#x60;needs_consent&#x60; are both true and &#x60;missing_caps&#x60; lists the rest. | [optional] [default to undefined]
**picker_available** | **boolean** | The Google Drive file picker can open: an admin set the Picker API key and this consent covers &#x60;drive.file&#x60;. | [optional] [default to false]
**admin_consent_available** | **boolean** | The tenant has an admin consent URL for this connector\&#39;s provider, so an admin can approve it for the whole organization. | [optional] [default to false]

## Example

```typescript
import { ConnectorStatusOut } from '@neulandai/neuland-hub-sdk';

const instance: ConnectorStatusOut = {
    connector_id,
    connector_public_id,
    name,
    auth_type,
    connected,
    needs_consent,
    needs_config,
    needs_oauth_client,
    needs_user_config,
    has_admin_config,
    can_disconnect,
    missing_caps,
    granted_caps,
    picker_available,
    admin_consent_available,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
