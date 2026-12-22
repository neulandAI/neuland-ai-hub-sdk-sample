# AssistantDuplicateOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**assistant** | [**Assistant**](Assistant.md) | The copy, private to the caller. | 
**files** | **int** | Files the copy takes. On a Spaces tenant their bytes are copied in the background: they show as uploading, then processing until ingested. | 
**skipped** | [**AssistantDuplicateSkipped**](AssistantDuplicateSkipped.md) |  | 

## Example

```python
from neuland_hub_sdk.models.assistant_duplicate_out import AssistantDuplicateOut

# TODO update the JSON string below
json = "{}"
# create an instance of AssistantDuplicateOut from a JSON string
assistant_duplicate_out_instance = AssistantDuplicateOut.from_json(json)
# print the JSON string representation of the object
print(AssistantDuplicateOut.to_json())

# convert the object into a dict
assistant_duplicate_out_dict = assistant_duplicate_out_instance.to_dict()
# create an instance of AssistantDuplicateOut from a dict
assistant_duplicate_out_from_dict = AssistantDuplicateOut.from_dict(assistant_duplicate_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


