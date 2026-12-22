# ApiKeyObject

One object a scoped key reaches, and how far.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Kind of object, as the sharing routes name it. | 
**id** | **str** | Public id of the object. | 
**role** | **str** | How far the key reaches it; never further than you do. | 

## Example

```python
from neuland_hub_sdk.models.api_key_object import ApiKeyObject

# TODO update the JSON string below
json = "{}"
# create an instance of ApiKeyObject from a JSON string
api_key_object_instance = ApiKeyObject.from_json(json)
# print the JSON string representation of the object
print(ApiKeyObject.to_json())

# convert the object into a dict
api_key_object_dict = api_key_object_instance.to_dict()
# create an instance of ApiKeyObject from a dict
api_key_object_from_dict = ApiKeyObject.from_dict(api_key_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


