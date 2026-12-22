# UsageSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**month** | **str** | Reporting month (YYYY-MM). | 
**period_start** | **datetime** | Start of the month (UTC). | 
**period_end** | **datetime** | Start of the next month (UTC), when the budget resets. | 
**is_current_month** | **bool** | Whether the month is still running. | 
**days_in_month** | **int** |  | 
**days_elapsed** | **float** |  | 
**cost** | **float** | Your cost in the month. | 
**budget** | **float** |  | 
**budget_source** | **str** |  | 
**plan_status** | [**PlanStatus**](PlanStatus.md) | Classification of the tenant&#39;s active plan. | 
**remaining** | **float** |  | 
**percent_used** | **float** |  | 
**projected_month_end_cost** | **float** |  | 
**projected_over_budget** | **bool** |  | 
**messages** | **int** | Chat messages you sent. | 
**total_tokens** | **int** | Tokens used in the month. | 
**busiest_day** | [**BusiestDay**](BusiestDay.md) |  | 

## Example

```python
from neuland_hub_sdk.models.usage_summary import UsageSummary

# TODO update the JSON string below
json = "{}"
# create an instance of UsageSummary from a JSON string
usage_summary_instance = UsageSummary.from_json(json)
# print the JSON string representation of the object
print(UsageSummary.to_json())

# convert the object into a dict
usage_summary_dict = usage_summary_instance.to_dict()
# create an instance of UsageSummary from a dict
usage_summary_from_dict = UsageSummary.from_dict(usage_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


