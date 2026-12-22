# CompanyTemplateOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file_type** | [**CompanyTemplateType**](CompanyTemplateType.md) |  | 
**available** | **bool** | Whether the organization can set one up for this file type. | 
**name** | **str** |  | [optional] 
**published_at** | **datetime** |  | [optional] 
**version** | **str** |  | [optional] 
**previews** | **List[str]** | Its sample slides or pages in order, by path. | [optional] [default to []]
**setup_chat_id** | **UUID** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.company_template_out import CompanyTemplateOut

# TODO update the JSON string below
json = "{}"
# create an instance of CompanyTemplateOut from a JSON string
company_template_out_instance = CompanyTemplateOut.from_json(json)
# print the JSON string representation of the object
print(CompanyTemplateOut.to_json())

# convert the object into a dict
company_template_out_dict = company_template_out_instance.to_dict()
# create an instance of CompanyTemplateOut from a dict
company_template_out_from_dict = CompanyTemplateOut.from_dict(company_template_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


