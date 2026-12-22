# CustomConnectorOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Internal id, as the role grant lists key it. | 
**public_id** | **UUID** |  | 
**connector_id** | **str** |  | 
**name** | **str** |  | 
**description** | **str** |  | 
**url** | **str** |  | 
**enabled** | **bool** | Switched on for, and usable by, the caller. | 
**approval** | **str** |  | 
**header_names** | **List[str]** |  | 
**owner** | **str** |  | 
**auth_mode** | **str** |  | 
**send_identity** | **bool** |  | [optional] 
**signed_in** | **bool** | The caller has a stored sign-in. | 
**usable** | **bool** | The caller may use it in chat; false for an organisation MCP an admin manages but is outside the audience of. | 
**can_manage** | **bool** |  | 
**can_trust** | **bool** | The caller may manage it and holds &#x60;TRUST_CUSTOM_MCP&#x60;. | 
**trusted** | **bool** | Tools the server marks read-only run without approval. | 

## Example

```python
from neuland_hub_sdk.models.custom_connector_out import CustomConnectorOut

# TODO update the JSON string below
json = "{}"
# create an instance of CustomConnectorOut from a JSON string
custom_connector_out_instance = CustomConnectorOut.from_json(json)
# print the JSON string representation of the object
print(CustomConnectorOut.to_json())

# convert the object into a dict
custom_connector_out_dict = custom_connector_out_instance.to_dict()
# create an instance of CustomConnectorOut from a dict
custom_connector_out_from_dict = CustomConnectorOut.from_dict(custom_connector_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


