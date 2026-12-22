# CustomModelTestIn

A (possibly unsaved) configuration to probe. With `model_id`, the stored model fills in whatever is omitted, so a saved key need not be re-entered.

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
**model_id** | **UUID** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.custom_model_test_in import CustomModelTestIn

# TODO update the JSON string below
json = "{}"
# create an instance of CustomModelTestIn from a JSON string
custom_model_test_in_instance = CustomModelTestIn.from_json(json)
# print the JSON string representation of the object
print(CustomModelTestIn.to_json())

# convert the object into a dict
custom_model_test_in_dict = custom_model_test_in_instance.to_dict()
# create an instance of CustomModelTestIn from a dict
custom_model_test_in_from_dict = CustomModelTestIn.from_dict(custom_model_test_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


