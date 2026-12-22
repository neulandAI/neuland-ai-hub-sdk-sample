# ChatGroupIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name of the group, up to 32 characters after trimming; may be empty. | [optional] [default to '']
**color** | [**ChatGroupColor**](ChatGroupColor.md) | Colour of the group. | 

## Example

```python
from neuland_hub_sdk.models.chat_group_in import ChatGroupIn

# TODO update the JSON string below
json = "{}"
# create an instance of ChatGroupIn from a JSON string
chat_group_in_instance = ChatGroupIn.from_json(json)
# print the JSON string representation of the object
print(ChatGroupIn.to_json())

# convert the object into a dict
chat_group_in_dict = chat_group_in_instance.to_dict()
# create an instance of ChatGroupIn from a dict
chat_group_in_from_dict = ChatGroupIn.from_dict(chat_group_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


