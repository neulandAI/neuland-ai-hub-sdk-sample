# MyDataOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**chats** | **int** | Chats you started, project chats included. Assistant playground chats and workflow chats are not counted. | 
**files** | **int** | Files you uploaded, in chats, projects, assistants or libraries. | 

## Example

```python
from neuland_hub_sdk.models.my_data_out import MyDataOut

# TODO update the JSON string below
json = "{}"
# create an instance of MyDataOut from a JSON string
my_data_out_instance = MyDataOut.from_json(json)
# print the JSON string representation of the object
print(MyDataOut.to_json())

# convert the object into a dict
my_data_out_dict = my_data_out_instance.to_dict()
# create an instance of MyDataOut from a dict
my_data_out_from_dict = MyDataOut.from_dict(my_data_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


