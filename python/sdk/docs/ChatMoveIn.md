# ChatMoveIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**project_id** | **UUID** | Public id of the project to move it into. | 
**private** | **bool** | True (the default): the chat stays its owner&#39;s own, and only they see it in the project, whatever it was before; a shared chat moved without false turns private and takes its files along. False: every member of the project can read all of it, its files included, and files sent while it was shared in another project become this project&#39;s files. On the Spaces runtime a shared chat is a team chat, where the agent answers only when mentioned. A chat with messages, files or libraries from other people cannot move in shared, nor leave the shared project chat they wrote in. | [optional] [default to True]

## Example

```python
from neuland_hub_sdk.models.chat_move_in import ChatMoveIn

# TODO update the JSON string below
json = "{}"
# create an instance of ChatMoveIn from a JSON string
chat_move_in_instance = ChatMoveIn.from_json(json)
# print the JSON string representation of the object
print(ChatMoveIn.to_json())

# convert the object into a dict
chat_move_in_dict = chat_move_in_instance.to_dict()
# create an instance of ChatMoveIn from a dict
chat_move_in_from_dict = ChatMoveIn.from_dict(chat_move_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


