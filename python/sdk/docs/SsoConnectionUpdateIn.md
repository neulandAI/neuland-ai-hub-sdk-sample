# SsoConnectionUpdateIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**client_id** | **str** |  | [optional] 
**client_secret** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**jit_provisioning** | **bool** |  | [optional] 
**domains** | **List[str]** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.sso_connection_update_in import SsoConnectionUpdateIn

# TODO update the JSON string below
json = "{}"
# create an instance of SsoConnectionUpdateIn from a JSON string
sso_connection_update_in_instance = SsoConnectionUpdateIn.from_json(json)
# print the JSON string representation of the object
print(SsoConnectionUpdateIn.to_json())

# convert the object into a dict
sso_connection_update_in_dict = sso_connection_update_in_instance.to_dict()
# create an instance of SsoConnectionUpdateIn from a dict
sso_connection_update_in_from_dict = SsoConnectionUpdateIn.from_dict(sso_connection_update_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


