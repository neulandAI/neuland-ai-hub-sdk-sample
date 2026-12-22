# UsageBreakdown


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**month** | **str** |  | 
**models** | [**List[ModelShare]**](ModelShare.md) | Most-used model first. | 
**apps** | [**List[AppShare]**](AppShare.md) | One entry per app, zeros included. | 

## Example

```python
from neuland_hub_sdk.models.usage_breakdown import UsageBreakdown

# TODO update the JSON string below
json = "{}"
# create an instance of UsageBreakdown from a JSON string
usage_breakdown_instance = UsageBreakdown.from_json(json)
# print the JSON string representation of the object
print(UsageBreakdown.to_json())

# convert the object into a dict
usage_breakdown_dict = usage_breakdown_instance.to_dict()
# create an instance of UsageBreakdown from a dict
usage_breakdown_from_dict = UsageBreakdown.from_dict(usage_breakdown_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


