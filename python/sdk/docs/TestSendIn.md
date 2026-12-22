# TestSendIn

Payload for sending a test email of a template.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**to** | **str** | Address the test email is sent to. | 

## Example

```python
from neuland_hub_sdk.models.test_send_in import TestSendIn

# TODO update the JSON string below
json = "{}"
# create an instance of TestSendIn from a JSON string
test_send_in_instance = TestSendIn.from_json(json)
# print the JSON string representation of the object
print(TestSendIn.to_json())

# convert the object into a dict
test_send_in_dict = test_send_in_instance.to_dict()
# create an instance of TestSendIn from a dict
test_send_in_from_dict = TestSendIn.from_dict(test_send_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


