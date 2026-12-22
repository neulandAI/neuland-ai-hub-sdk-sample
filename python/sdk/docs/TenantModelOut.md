# TenantModelOut

One row of the tenant's model list: a platform model or one the tenant added.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | Public id of the catalog model. | 
**name** | **str** |  | 
**description** | **str** |  | [optional] 
**type** | **str** |  | 
**source** | [**ModelSourceEnum**](ModelSourceEnum.md) |  | 
**editable** | **bool** | True for a model this tenant added itself. | 
**provider** | **str** | Maker of the model, e.g. &#x60;anthropic&#x60;. | 
**hosted_on** | **str** |  | [optional] 
**region** | **str** |  | [optional] 
**data_residency** | **str** |  | 
**gdpr_compliant** | **bool** |  | 
**tier** | [**ModelTierEnum**](ModelTierEnum.md) |  | [optional] 
**multi_modal** | **bool** |  | 
**enabled** | **bool** | Whether the tenant has the model turned on. | 
**is_default** | **bool** |  | 
**active** | **bool** | False once an operator took it out of service. | 
**max_tokens** | **int** | Chat-history budget in tokens. | 
**context_window** | **int** |  | [optional] 
**cost_prompt_tokens** | **str** |  | 
**cost_completion_tokens** | **str** |  | 
**cost_cached_tokens** | **str** |  | [optional] 
**cost_audio_per_minute** | **str** |  | [optional] 
**created_at** | **datetime** |  | 

## Example

```python
from neuland_hub_sdk.models.tenant_model_out import TenantModelOut

# TODO update the JSON string below
json = "{}"
# create an instance of TenantModelOut from a JSON string
tenant_model_out_instance = TenantModelOut.from_json(json)
# print the JSON string representation of the object
print(TenantModelOut.to_json())

# convert the object into a dict
tenant_model_out_dict = tenant_model_out_instance.to_dict()
# create an instance of TenantModelOut from a dict
tenant_model_out_from_dict = TenantModelOut.from_dict(tenant_model_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


