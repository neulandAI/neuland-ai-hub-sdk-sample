# ResetSsoIdentityOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identities_removed** | **int** | Stored IdP identities removed. | 
**sessions_ended** | **int** | Open sessions of the user that ended. | 

## Example

```python
from neuland_hub_sdk.models.reset_sso_identity_out import ResetSsoIdentityOut

# TODO update the JSON string below
json = "{}"
# create an instance of ResetSsoIdentityOut from a JSON string
reset_sso_identity_out_instance = ResetSsoIdentityOut.from_json(json)
# print the JSON string representation of the object
print(ResetSsoIdentityOut.to_json())

# convert the object into a dict
reset_sso_identity_out_dict = reset_sso_identity_out_instance.to_dict()
# create an instance of ResetSsoIdentityOut from a dict
reset_sso_identity_out_from_dict = ResetSsoIdentityOut.from_dict(reset_sso_identity_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


