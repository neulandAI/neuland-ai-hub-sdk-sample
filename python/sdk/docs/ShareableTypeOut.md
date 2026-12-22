# ShareableTypeOut

One type the caller's tenant shares, and who may share it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_type** | **str** |  | 
**roles** | **List[str]** | The tiers a share may give. | 
**subject_kinds** | **List[str]** |  | 
**sharer** | [**Tier**](Tier.md) |  | 
**permission** | **str** |  | 

## Example

```python
from neuland_hub_sdk.models.shareable_type_out import ShareableTypeOut

# TODO update the JSON string below
json = "{}"
# create an instance of ShareableTypeOut from a JSON string
shareable_type_out_instance = ShareableTypeOut.from_json(json)
# print the JSON string representation of the object
print(ShareableTypeOut.to_json())

# convert the object into a dict
shareable_type_out_dict = shareable_type_out_instance.to_dict()
# create an instance of ShareableTypeOut from a dict
shareable_type_out_from_dict = ShareableTypeOut.from_dict(shareable_type_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


