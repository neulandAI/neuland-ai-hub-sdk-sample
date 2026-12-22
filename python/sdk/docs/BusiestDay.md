# BusiestDay


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **date** | UTC day with the most tokens in the month. | 
**total_tokens** | **int** | Tokens used on that day. | 

## Example

```python
from neuland_hub_sdk.models.busiest_day import BusiestDay

# TODO update the JSON string below
json = "{}"
# create an instance of BusiestDay from a JSON string
busiest_day_instance = BusiestDay.from_json(json)
# print the JSON string representation of the object
print(BusiestDay.to_json())

# convert the object into a dict
busiest_day_dict = busiest_day_instance.to_dict()
# create an instance of BusiestDay from a dict
busiest_day_from_dict = BusiestDay.from_dict(busiest_day_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


