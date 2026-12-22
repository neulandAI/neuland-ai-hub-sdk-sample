# AssistantId

Filter to a single assistant by public id (UUID); the internal integer id is still accepted.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from neuland_hub_sdk.models.assistant_id import AssistantId

# TODO update the JSON string below
json = "{}"
# create an instance of AssistantId from a JSON string
assistant_id_instance = AssistantId.from_json(json)
# print the JSON string representation of the object
print(AssistantId.to_json())

# convert the object into a dict
assistant_id_dict = assistant_id_instance.to_dict()
# create an instance of AssistantId from a dict
assistant_id_from_dict = AssistantId.from_dict(assistant_id_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


