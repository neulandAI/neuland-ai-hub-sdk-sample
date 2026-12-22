# TenantCell


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**topic** | [**Topic**](Topic.md) |  | 
**channel** | [**Channel**](Channel.md) |  | 
**enabled** | **bool** |  | 
**locked** | **bool** |  | [optional] [default to False]

## Example

```python
from neuland_hub_sdk.models.tenant_cell import TenantCell

# TODO update the JSON string below
json = "{}"
# create an instance of TenantCell from a JSON string
tenant_cell_instance = TenantCell.from_json(json)
# print the JSON string representation of the object
print(TenantCell.to_json())

# convert the object into a dict
tenant_cell_dict = tenant_cell_instance.to_dict()
# create an instance of TenantCell from a dict
tenant_cell_from_dict = TenantCell.from_dict(tenant_cell_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


