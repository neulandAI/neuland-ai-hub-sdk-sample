# CallOutput

What the call returned, or its `error` if it failed. Null in `GET /chats/{chat_id}/turns`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from neuland_hub_sdk.models.call_output import CallOutput

# TODO update the JSON string below
json = "{}"
# create an instance of CallOutput from a JSON string
call_output_instance = CallOutput.from_json(json)
# print the JSON string representation of the object
print(CallOutput.to_json())

# convert the object into a dict
call_output_dict = call_output_instance.to_dict()
# create an instance of CallOutput from a dict
call_output_from_dict = CallOutput.from_dict(call_output_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


