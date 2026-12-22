# DailyUsage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **date** | UTC day. | 
**total_tokens** | **int** | Tokens used on the day. | 
**cost** | **float** | Cost on the day. | 
**above_budget** | **bool** | Whether the day used more than &#x60;high_usage_factor&#x60; × the daily token budget. Always false without a daily token budget. | 

## Example

```python
from neuland_hub_sdk.models.daily_usage import DailyUsage

# TODO update the JSON string below
json = "{}"
# create an instance of DailyUsage from a JSON string
daily_usage_instance = DailyUsage.from_json(json)
# print the JSON string representation of the object
print(DailyUsage.to_json())

# convert the object into a dict
daily_usage_dict = daily_usage_instance.to_dict()
# create an instance of DailyUsage from a dict
daily_usage_from_dict = DailyUsage.from_dict(daily_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


