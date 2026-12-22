# AssistantCatalogModelOut

The model a catalog item brings, readable before installing it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**llm_catalog_public_id** | **UUID** |  | [optional] 
**name** | **str** |  | [optional] 
**available** | **bool** | Whether the caller may use the model. Install keeps it only then; otherwise the installed agent gets the caller&#39;s default model. | 

## Example

```python
from neuland_hub_sdk.models.assistant_catalog_model_out import AssistantCatalogModelOut

# TODO update the JSON string below
json = "{}"
# create an instance of AssistantCatalogModelOut from a JSON string
assistant_catalog_model_out_instance = AssistantCatalogModelOut.from_json(json)
# print the JSON string representation of the object
print(AssistantCatalogModelOut.to_json())

# convert the object into a dict
assistant_catalog_model_out_dict = assistant_catalog_model_out_instance.to_dict()
# create an instance of AssistantCatalogModelOut from a dict
assistant_catalog_model_out_from_dict = AssistantCatalogModelOut.from_dict(assistant_catalog_model_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


