# SsoConnectionDeletedOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sessions_ended** | **int** | Sessions signed in through it, ended. | 
**users_deactivated** | **int** | Users who could sign in only through it, deactivated; their data is kept. | 

## Example

```python
from neuland_hub_sdk.models.sso_connection_deleted_out import SsoConnectionDeletedOut

# TODO update the JSON string below
json = "{}"
# create an instance of SsoConnectionDeletedOut from a JSON string
sso_connection_deleted_out_instance = SsoConnectionDeletedOut.from_json(json)
# print the JSON string representation of the object
print(SsoConnectionDeletedOut.to_json())

# convert the object into a dict
sso_connection_deleted_out_dict = sso_connection_deleted_out_instance.to_dict()
# create an instance of SsoConnectionDeletedOut from a dict
sso_connection_deleted_out_from_dict = SsoConnectionDeletedOut.from_dict(sso_connection_deleted_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


