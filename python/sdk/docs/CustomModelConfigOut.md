# CustomModelConfigOut

What the edit form needs to prefill a tenant's model; secrets are never sent.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**hosting** | [**Hosting**](Hosting.md) |  | 
**name** | **str** |  | 
**description** | **str** |  | [optional] 
**provider** | **str** |  | 
**deployment_name** | **str** |  | 
**endpoint** | **str** |  | [optional] 
**api_version** | **str** |  | [optional] 
**project_id** | **str** |  | [optional] 
**region** | **str** |  | [optional] 
**has_api_key** | **bool** |  | 
**has_service_account** | **bool** |  | 
**type** | **str** |  | 
**tier** | [**ModelTierEnum**](ModelTierEnum.md) |  | [optional] 
**multi_modal** | **bool** |  | 
**gdpr_compliant** | **bool** |  | 
**supports_reasoning_effort** | **bool** |  | 
**reasoning_efforts** | **List[str]** |  | [optional] 
**max_tokens** | **int** |  | 
**timeout** | **int** |  | 
**temperature** | **float** |  | [optional] 
**cost_prompt_tokens** | **str** |  | 
**cost_completion_tokens** | **str** |  | 
**cost_cached_tokens** | **str** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.custom_model_config_out import CustomModelConfigOut

# TODO update the JSON string below
json = "{}"
# create an instance of CustomModelConfigOut from a JSON string
custom_model_config_out_instance = CustomModelConfigOut.from_json(json)
# print the JSON string representation of the object
print(CustomModelConfigOut.to_json())

# convert the object into a dict
custom_model_config_out_dict = custom_model_config_out_instance.to_dict()
# create an instance of CustomModelConfigOut from a dict
custom_model_config_out_from_dict = CustomModelConfigOut.from_dict(custom_model_config_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


