# ChatGroup

A user's own named, coloured group of chats in the sidebar. Personal: nobody else sees it, and grouping a chat never changes who can read it. The frontend reads groups over PostgREST; `chat_group_items` holds the chats in them.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **datetime** | UTC timestamp when the record was created. | [optional] 
**updated_at** | **datetime** | UTC timestamp when the record was last updated. | [optional] 
**id** | **int** |  | [optional] 
**public_id** | **UUID** | Public, non-enumerable external identifier for the group. | [optional] 
**creator_user_id** | **int** | ID of the user whose group this is. | 
**name** | **str** | Name of the group; empty for an unnamed one. | 
**color** | **str** | Palette key of the group&#39;s colour. | 

## Example

```python
from neuland_hub_sdk.models.chat_group import ChatGroup

# TODO update the JSON string below
json = "{}"
# create an instance of ChatGroup from a JSON string
chat_group_instance = ChatGroup.from_json(json)
# print the JSON string representation of the object
print(ChatGroup.to_json())

# convert the object into a dict
chat_group_dict = chat_group_instance.to_dict()
# create an instance of ChatGroup from a dict
chat_group_from_dict = ChatGroup.from_dict(chat_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


