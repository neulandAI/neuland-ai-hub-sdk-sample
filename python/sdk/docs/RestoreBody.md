# RestoreBody


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** |  | 
**version** | **str** | The &#x60;id&#x60; the file&#39;s history lists it by | 

## Example

```python
from neuland_hub_sdk.models.restore_body import RestoreBody

# TODO update the JSON string below
json = "{}"
# create an instance of RestoreBody from a JSON string
restore_body_instance = RestoreBody.from_json(json)
# print the JSON string representation of the object
print(RestoreBody.to_json())

# convert the object into a dict
restore_body_dict = restore_body_instance.to_dict()
# create an instance of RestoreBody from a dict
restore_body_from_dict = RestoreBody.from_dict(restore_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


