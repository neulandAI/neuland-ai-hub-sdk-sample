# ConvertBody


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** | Workspace-relative path of an HTML page or a Markdown file | 

## Example

```python
from neuland_hub_sdk.models.convert_body import ConvertBody

# TODO update the JSON string below
json = "{}"
# create an instance of ConvertBody from a JSON string
convert_body_instance = ConvertBody.from_json(json)
# print the JSON string representation of the object
print(ConvertBody.to_json())

# convert the object into a dict
convert_body_dict = convert_body_instance.to_dict()
# create an instance of ConvertBody from a dict
convert_body_from_dict = ConvertBody.from_dict(convert_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


