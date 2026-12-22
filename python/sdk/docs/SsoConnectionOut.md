# SsoConnectionOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | Public id of the connection. | 
**name** | **str** |  | 
**provider_key** | [**OAuth2ProviderEnum**](OAuth2ProviderEnum.md) |  | 
**issuer** | **str** |  | 
**client_id** | **str** |  | 
**has_client_secret** | **bool** |  | 
**status** | **str** |  | 
**enabled** | **bool** | Deprecated: &#x60;status&#x60; is &#x60;active&#x60;. | 
**jit_provisioning** | **bool** |  | 
**domains** | **List[str]** |  | 
**linked_domains** | [**List[SsoLinkedDomainOut]**](SsoLinkedDomainOut.md) | The linked domains with their verification status. | 
**redirect_uri** | **str** |  | 
**created_at** | **datetime** |  | 
**updated_at** | **datetime** |  | 
**last_test_succeeded_at** | **datetime** |  | 
**last_login_at** | **datetime** |  | 
**last_error_code** | **str** |  | 
**last_error_message** | **str** |  | 
**last_error_at** | **datetime** |  | 
**sessions_ended** | **int** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.sso_connection_out import SsoConnectionOut

# TODO update the JSON string below
json = "{}"
# create an instance of SsoConnectionOut from a JSON string
sso_connection_out_instance = SsoConnectionOut.from_json(json)
# print the JSON string representation of the object
print(SsoConnectionOut.to_json())

# convert the object into a dict
sso_connection_out_dict = sso_connection_out_instance.to_dict()
# create an instance of SsoConnectionOut from a dict
sso_connection_out_from_dict = SsoConnectionOut.from_dict(sso_connection_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


