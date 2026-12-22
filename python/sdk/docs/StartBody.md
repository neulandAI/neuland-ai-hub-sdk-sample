# StartBody

`request_id` is the page's own id for one click, so a retry starts nothing new. nnext refuses `text` and `input` together; neither is a start with no request text.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** |  | 
**text** | **str** |  | [optional] 
**input** | **Dict[str, object]** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.start_body import StartBody

# TODO update the JSON string below
json = "{}"
# create an instance of StartBody from a JSON string
start_body_instance = StartBody.from_json(json)
# print the JSON string representation of the object
print(StartBody.to_json())

# convert the object into a dict
start_body_dict = start_body_instance.to_dict()
# create an instance of StartBody from a dict
start_body_from_dict = StartBody.from_dict(start_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


