# UsageQueryRequest

Request for the unified usage aggregation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**date_start** | **datetime** | Inclusive start of the window. | 
**date_end** | **datetime** | Inclusive end of the window. | 
**bucket** | **str** |  | [optional] 
**group_by** | **List[str]** | Categorical dimensions to break the totals down by. &#39;user&#39; and &#39;group&#39; require the tenant&#39;s user-level-analytics opt-in. | [optional] 
**source** | **str** |  | [optional] 
**model** | **str** |  | [optional] 
**provider** | **str** |  | [optional] 
**assistant_id** | [**AssistantId**](AssistantId.md) |  | [optional] 
**assistant_public_id** | **UUID** |  | [optional] 
**project_id** | [**ProjectId**](ProjectId.md) |  | [optional] 
**limit** | **int** |  | [optional] 
**offset** | **int** | Row offset, for paginating rankings. | [optional] [default to 0]

## Example

```python
from neuland_hub_sdk.models.usage_query_request import UsageQueryRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UsageQueryRequest from a JSON string
usage_query_request_instance = UsageQueryRequest.from_json(json)
# print the JSON string representation of the object
print(UsageQueryRequest.to_json())

# convert the object into a dict
usage_query_request_dict = usage_query_request_instance.to_dict()
# create an instance of UsageQueryRequest from a dict
usage_query_request_from_dict = UsageQueryRequest.from_dict(usage_query_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


