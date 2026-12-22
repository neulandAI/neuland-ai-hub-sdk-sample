# TestSendOut

Result of a test send.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sent** | **bool** | Whether the mail server accepted the email. | 

## Example

```python
from neuland_hub_sdk.models.test_send_out import TestSendOut

# TODO update the JSON string below
json = "{}"
# create an instance of TestSendOut from a JSON string
test_send_out_instance = TestSendOut.from_json(json)
# print the JSON string representation of the object
print(TestSendOut.to_json())

# convert the object into a dict
test_send_out_dict = test_send_out_instance.to_dict()
# create an instance of TestSendOut from a dict
test_send_out_from_dict = TestSendOut.from_dict(test_send_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


