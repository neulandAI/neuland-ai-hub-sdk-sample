# UsageRow


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cost** | **float** | Total cost. | 
**total_tokens** | **int** | Total tokens. | 
**prompt_tokens** | **int** | Prompt tokens. | 
**completion_tokens** | **int** | Completion tokens. | 
**requests** | **int** | Number of usage records. | 
**cached_prompt_tokens** | **int** | Prompt tokens read from the provider cache. | [optional] [default to 0]
**cache_creation_tokens** | **int** | Prompt tokens written to the provider cache. | [optional] [default to 0]
**reasoning_tokens** | **int** | Reasoning tokens, already included in completion_tokens. | [optional] [default to 0]
**group** | [**Dict[str, ResponseAuthGetEntraGroupsValue]**](ResponseAuthGetEntraGroupsValue.md) | Dimension values for this group, keyed by dimension name. A null value means the dimension was unattributed for these rows. | 
**bucket** | **str** |  | [optional] 
**entities** | [**Dict[str, EntitiesValue]**](EntitiesValue.md) | Public id of the row&#39;s assistant and project, keyed by dimension like group; null where group is null. | [optional] 

## Example

```python
from neuland_hub_sdk.models.usage_row import UsageRow

# TODO update the JSON string below
json = "{}"
# create an instance of UsageRow from a JSON string
usage_row_instance = UsageRow.from_json(json)
# print the JSON string representation of the object
print(UsageRow.to_json())

# convert the object into a dict
usage_row_dict = usage_row_instance.to_dict()
# create an instance of UsageRow from a dict
usage_row_from_dict = UsageRow.from_dict(usage_row_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


