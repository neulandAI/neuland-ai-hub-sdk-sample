# DailyUsageResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**month** | **str** |  | 
**days_in_month** | **int** |  | 
**daily_budget_cost** | **float** |  | 
**daily_budget_tokens** | **int** |  | 
**high_usage_factor** | **float** | Multiple of daily_budget_tokens above which a day is flagged. | 
**days** | [**List[DailyUsage]**](DailyUsage.md) | Every day of the month in order, zero-filled where unused. | 

## Example

```python
from neuland_hub_sdk.models.daily_usage_response import DailyUsageResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DailyUsageResponse from a JSON string
daily_usage_response_instance = DailyUsageResponse.from_json(json)
# print the JSON string representation of the object
print(DailyUsageResponse.to_json())

# convert the object into a dict
daily_usage_response_dict = daily_usage_response_instance.to_dict()
# create an instance of DailyUsageResponse from a dict
daily_usage_response_from_dict = DailyUsageResponse.from_dict(daily_usage_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


