# CustomModelUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**hosting** | [**Hosting**](Hosting.md) |  | [optional] 
**provider** | **str** |  | [optional] 
**deployment_name** | **str** |  | [optional] 
**endpoint** | **str** |  | [optional] 
**api_version** | **str** |  | [optional] 
**api_key** | **str** |  | [optional] 
**service_account_info** | **Dict[str, object]** |  | [optional] 
**project_id** | **str** |  | [optional] 
**region** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**max_tokens** | **int** |  | [optional] 
**timeout** | **int** |  | [optional] 
**temperature** | **float** |  | [optional] 
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**tier** | [**ModelTierEnum**](ModelTierEnum.md) |  | [optional] 
**multi_modal** | **bool** |  | [optional] 
**gdpr_compliant** | **bool** |  | [optional] 
**supports_reasoning_effort** | **bool** |  | [optional] 
**reasoning_efforts** | **List[str]** |  | [optional] 
**cost_prompt_tokens** | [**CostPromptTokens**](CostPromptTokens.md) |  | [optional] 
**cost_completion_tokens** | [**CostCompletionTokens**](CostCompletionTokens.md) |  | [optional] 
**cost_cached_tokens** | [**CostCachedTokens**](CostCachedTokens.md) |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.custom_model_update import CustomModelUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of CustomModelUpdate from a JSON string
custom_model_update_instance = CustomModelUpdate.from_json(json)
# print the JSON string representation of the object
print(CustomModelUpdate.to_json())

# convert the object into a dict
custom_model_update_dict = custom_model_update_instance.to_dict()
# create an instance of CustomModelUpdate from a dict
custom_model_update_from_dict = CustomModelUpdate.from_dict(custom_model_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


