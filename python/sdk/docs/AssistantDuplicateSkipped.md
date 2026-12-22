# AssistantDuplicateSkipped

What a duplicate left out: whatever the routes adding each would refuse.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tools** | **int** | Tools the tenant has not enabled or the caller may not use. | 
**libraries** | **int** | Knowledge bases the caller cannot open. | 
**tags** | **int** | Tags, when the caller may not tag assistants. | 
**files** | **int** | Files the caller may not copy, whose stored file is gone, or whose bytes cannot be copied on this tenant. | 
**model** | **bool** | True when the caller may not use the original&#39;s model: the copy runs on the tenant&#39;s default. | 

## Example

```python
from neuland_hub_sdk.models.assistant_duplicate_skipped import AssistantDuplicateSkipped

# TODO update the JSON string below
json = "{}"
# create an instance of AssistantDuplicateSkipped from a JSON string
assistant_duplicate_skipped_instance = AssistantDuplicateSkipped.from_json(json)
# print the JSON string representation of the object
print(AssistantDuplicateSkipped.to_json())

# convert the object into a dict
assistant_duplicate_skipped_dict = assistant_duplicate_skipped_instance.to_dict()
# create an instance of AssistantDuplicateSkipped from a dict
assistant_duplicate_skipped_from_dict = AssistantDuplicateSkipped.from_dict(assistant_duplicate_skipped_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


