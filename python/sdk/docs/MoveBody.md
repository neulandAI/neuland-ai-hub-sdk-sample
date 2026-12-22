# MoveBody


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**src** | **str** |  | 
**dst** | **str** |  | 
**on_conflict** | **str** |  | [optional] [default to 'fail']

## Example

```python
from neuland_hub_sdk.models.move_body import MoveBody

# TODO update the JSON string below
json = "{}"
# create an instance of MoveBody from a JSON string
move_body_instance = MoveBody.from_json(json)
# print the JSON string representation of the object
print(MoveBody.to_json())

# convert the object into a dict
move_body_dict = move_body_instance.to_dict()
# create an instance of MoveBody from a dict
move_body_from_dict = MoveBody.from_dict(move_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


