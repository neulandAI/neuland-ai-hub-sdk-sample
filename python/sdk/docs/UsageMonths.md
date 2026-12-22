# UsageMonths


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**months** | **List[str]** | Months with usage, newest first. Always has the current month. | 

## Example

```python
from neuland_hub_sdk.models.usage_months import UsageMonths

# TODO update the JSON string below
json = "{}"
# create an instance of UsageMonths from a JSON string
usage_months_instance = UsageMonths.from_json(json)
# print the JSON string representation of the object
print(UsageMonths.to_json())

# convert the object into a dict
usage_months_dict = usage_months_instance.to_dict()
# create an instance of UsageMonths from a dict
usage_months_from_dict = UsageMonths.from_dict(usage_months_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


