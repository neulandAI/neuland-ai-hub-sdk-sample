# OpenFileIn

A workspace file a pane shows, and the page it is on where it has pages.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** |  | 
**page** | **int** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.open_file_in import OpenFileIn

# TODO update the JSON string below
json = "{}"
# create an instance of OpenFileIn from a JSON string
open_file_in_instance = OpenFileIn.from_json(json)
# print the JSON string representation of the object
print(OpenFileIn.to_json())

# convert the object into a dict
open_file_in_dict = open_file_in_instance.to_dict()
# create an instance of OpenFileIn from a dict
open_file_in_from_dict = OpenFileIn.from_dict(open_file_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


