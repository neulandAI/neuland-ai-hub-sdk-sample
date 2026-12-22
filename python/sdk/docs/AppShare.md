# AppShare


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**app** | **str** | HUB app the usage came from. api: calls made with your API keys. | 
**cost** | **float** |  | 
**total_tokens** | **int** |  | 
**share** | **float** | Percent of your cost (of tokens when the month cost nothing). | 

## Example

```python
from neuland_hub_sdk.models.app_share import AppShare

# TODO update the JSON string below
json = "{}"
# create an instance of AppShare from a JSON string
app_share_instance = AppShare.from_json(json)
# print the JSON string representation of the object
print(AppShare.to_json())

# convert the object into a dict
app_share_dict = app_share_instance.to_dict()
# create an instance of AppShare from a dict
app_share_from_dict = AppShare.from_dict(app_share_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


