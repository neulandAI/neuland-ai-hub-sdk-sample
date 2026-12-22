# ChatGroupUpdateIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | New name, up to 32 characters after trimming; may be empty. | [optional] 
**color** | [**ChatGroupColor**](ChatGroupColor.md) | New colour. | [optional] 

## Example

```python
from neuland_hub_sdk.models.chat_group_update_in import ChatGroupUpdateIn

# TODO update the JSON string below
json = "{}"
# create an instance of ChatGroupUpdateIn from a JSON string
chat_group_update_in_instance = ChatGroupUpdateIn.from_json(json)
# print the JSON string representation of the object
print(ChatGroupUpdateIn.to_json())

# convert the object into a dict
chat_group_update_in_dict = chat_group_update_in_instance.to_dict()
# create an instance of ChatGroupUpdateIn from a dict
chat_group_update_in_from_dict = ChatGroupUpdateIn.from_dict(chat_group_update_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


