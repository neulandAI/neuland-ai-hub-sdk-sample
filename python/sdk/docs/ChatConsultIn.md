# ChatConsultIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**on** | **bool** | Whether this chat may consult the caller&#39;s agents. | 

## Example

```python
from neuland_hub_sdk.models.chat_consult_in import ChatConsultIn

# TODO update the JSON string below
json = "{}"
# create an instance of ChatConsultIn from a JSON string
chat_consult_in_instance = ChatConsultIn.from_json(json)
# print the JSON string representation of the object
print(ChatConsultIn.to_json())

# convert the object into a dict
chat_consult_in_dict = chat_consult_in_instance.to_dict()
# create an instance of ChatConsultIn from a dict
chat_consult_in_from_dict = ChatConsultIn.from_dict(chat_consult_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


