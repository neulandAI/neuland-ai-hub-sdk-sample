# TemplateChatOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**chat_id** | **UUID** | Public id of the chat that does it. | 

## Example

```python
from neuland_hub_sdk.models.template_chat_out import TemplateChatOut

# TODO update the JSON string below
json = "{}"
# create an instance of TemplateChatOut from a JSON string
template_chat_out_instance = TemplateChatOut.from_json(json)
# print the JSON string representation of the object
print(TemplateChatOut.to_json())

# convert the object into a dict
template_chat_out_dict = template_chat_out_instance.to_dict()
# create an instance of TemplateChatOut from a dict
template_chat_out_from_dict = TemplateChatOut.from_dict(template_chat_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


