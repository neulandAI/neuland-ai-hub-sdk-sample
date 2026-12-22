# CustomConnectorUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**send_identity** | **bool** |  | [optional] 
**trusted** | **bool** |  | [optional] 
**approval** | **str** |  | [optional] 
**url** | **str** |  | [optional] 
**headers** | **Dict[str, str]** |  | [optional] 
**auth_mode** | **str** |  | [optional] 
**oauth_client_mode** | **str** |  | [optional] 
**oauth_client_id** | **str** |  | [optional] 
**oauth_client_secret** | **str** |  | [optional] 
**expected_url** | **str** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.custom_connector_update import CustomConnectorUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of CustomConnectorUpdate from a JSON string
custom_connector_update_instance = CustomConnectorUpdate.from_json(json)
# print the JSON string representation of the object
print(CustomConnectorUpdate.to_json())

# convert the object into a dict
custom_connector_update_dict = custom_connector_update_instance.to_dict()
# create an instance of CustomConnectorUpdate from a dict
custom_connector_update_from_dict = CustomConnectorUpdate.from_dict(custom_connector_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


