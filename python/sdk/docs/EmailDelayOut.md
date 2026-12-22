# EmailDelayOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**minutes** | **int** |  | 
**default_minutes** | **int** |  | 
**choices** | **List[int]** |  | [optional] [default to [5, 15, 60]]

## Example

```python
from neuland_hub_sdk.models.email_delay_out import EmailDelayOut

# TODO update the JSON string below
json = "{}"
# create an instance of EmailDelayOut from a JSON string
email_delay_out_instance = EmailDelayOut.from_json(json)
# print the JSON string representation of the object
print(EmailDelayOut.to_json())

# convert the object into a dict
email_delay_out_dict = email_delay_out_instance.to_dict()
# create an instance of EmailDelayOut from a dict
email_delay_out_from_dict = EmailDelayOut.from_dict(email_delay_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


