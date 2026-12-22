# UsageEntity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**public_id** | **UUID** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.usage_entity import UsageEntity

# TODO update the JSON string below
json = "{}"
# create an instance of UsageEntity from a JSON string
usage_entity_instance = UsageEntity.from_json(json)
# print the JSON string representation of the object
print(UsageEntity.to_json())

# convert the object into a dict
usage_entity_dict = usage_entity_instance.to_dict()
# create an instance of UsageEntity from a dict
usage_entity_from_dict = UsageEntity.from_dict(usage_entity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


