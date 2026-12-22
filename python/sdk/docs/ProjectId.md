# ProjectId

Filter to a single project by public id (UUID); the internal integer id is still accepted.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from neuland_hub_sdk.models.project_id import ProjectId

# TODO update the JSON string below
json = "{}"
# create an instance of ProjectId from a JSON string
project_id_instance = ProjectId.from_json(json)
# print the JSON string representation of the object
print(ProjectId.to_json())

# convert the object into a dict
project_id_dict = project_id_instance.to_dict()
# create an instance of ProjectId from a dict
project_id_from_dict = ProjectId.from_dict(project_id_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


