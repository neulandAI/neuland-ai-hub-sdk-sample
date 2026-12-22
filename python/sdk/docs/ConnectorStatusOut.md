# ConnectorStatusOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**connector_id** | **int** | Internal id of the connector (deprecated; use connector_public_id). | 
**connector_public_id** | **UUID** | Public id of the connector. Use it for the consent, credential, and config endpoints (which are keyed by public id). | 
**name** | **str** | Human-readable connector name. | 
**auth_type** | [**ConnectorAuthType**](ConnectorAuthType.md) | Authentication mechanism the connector uses. | 
**connected** | **bool** | Whether the caller can use the connector: all required config is present and consent covers at least one capability. A partial grant is connected while &#x60;needs_consent&#x60; is still true. | 
**needs_consent** | **bool** | OAuth authorization is required before the connector can be used. | 
**needs_config** | **bool** | An admin credential template part is required but not yet set, or the tenant has no OAuth client for the connector&#39;s provider. | 
**needs_oauth_client** | **bool** | The tenant has no OAuth client for the connector&#39;s provider, which a superadmin sets up; &#x60;needs_config&#x60; is true as well. | [optional] [default to False]
**needs_user_config** | **bool** | A per-user credential template part is required but not yet set. | 
**has_admin_config** | **bool** | The connector has an admin-managed credential part. | 
**can_disconnect** | **bool** | The caller has a per-user part to remove (OAuth consent or per-user credential). | 
**missing_caps** | **List[Optional[str]]** | Capabilities not yet granted; empty unless consent is needed. | 
**granted_caps** | **List[Optional[str]]** | Capabilities the caller&#39;s consent covers; on a partial grant &#x60;connected&#x60; and &#x60;needs_consent&#x60; are both true and &#x60;missing_caps&#x60; lists the rest. | [optional] 
**picker_available** | **bool** | The Google Drive file picker can open: an admin set the Picker API key and this consent covers &#x60;drive.file&#x60;. | [optional] [default to False]
**admin_consent_available** | **bool** | The tenant has an admin consent URL for this connector&#39;s provider, so an admin can approve it for the whole organization. | [optional] [default to False]

## Example

```python
from neuland_hub_sdk.models.connector_status_out import ConnectorStatusOut

# TODO update the JSON string below
json = "{}"
# create an instance of ConnectorStatusOut from a JSON string
connector_status_out_instance = ConnectorStatusOut.from_json(json)
# print the JSON string representation of the object
print(ConnectorStatusOut.to_json())

# convert the object into a dict
connector_status_out_dict = connector_status_out_instance.to_dict()
# create an instance of ConnectorStatusOut from a dict
connector_status_out_from_dict = ConnectorStatusOut.from_dict(connector_status_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


