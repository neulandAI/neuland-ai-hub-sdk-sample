# SsoConnectionIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**provider_key** | [**OAuth2ProviderEnum**](OAuth2ProviderEnum.md) | &#x60;azure-entra&#x60; or &#x60;keycloak&#x60;. | 
**issuer** | **str** | Issuer the IdP&#39;s tokens carry, an https URL; for Entra &#x60;https://login.microsoftonline.com/&lt;directory id&gt;/v2.0&#x60;. Immutable. | 
**client_id** | **str** |  | [optional] 
**client_secret** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**enabled** | **bool** | Deprecated: use &#x60;status&#x60;. Platform operators only. | [optional] [default to True]
**jit_provisioning** | **bool** | A first login through it creates the Hub user; false refuses people without an account (&#x60;sso_user_not_provisioned&#x60;). | [optional] [default to True]
**domains** | **List[str]** | The tenant&#39;s email domains whose users sign in through this connection; a tenant admin may link verified domains only. | [optional] 

## Example

```python
from neuland_hub_sdk.models.sso_connection_in import SsoConnectionIn

# TODO update the JSON string below
json = "{}"
# create an instance of SsoConnectionIn from a JSON string
sso_connection_in_instance = SsoConnectionIn.from_json(json)
# print the JSON string representation of the object
print(SsoConnectionIn.to_json())

# convert the object into a dict
sso_connection_in_dict = sso_connection_in_instance.to_dict()
# create an instance of SsoConnectionIn from a dict
sso_connection_in_from_dict = SsoConnectionIn.from_dict(sso_connection_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


