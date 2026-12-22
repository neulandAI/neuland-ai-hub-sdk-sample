# ScimTokenIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expires_in_days** | **int** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.scim_token_in import ScimTokenIn

# TODO update the JSON string below
json = "{}"
# create an instance of ScimTokenIn from a JSON string
scim_token_in_instance = ScimTokenIn.from_json(json)
# print the JSON string representation of the object
print(ScimTokenIn.to_json())

# convert the object into a dict
scim_token_in_dict = scim_token_in_instance.to_dict()
# create an instance of ScimTokenIn from a dict
scim_token_in_from_dict = ScimTokenIn.from_dict(scim_token_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


