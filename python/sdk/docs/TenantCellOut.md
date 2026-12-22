# TenantCellOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**topic** | [**Topic**](Topic.md) |  | 
**channel** | [**Channel**](Channel.md) |  | 
**enabled** | **bool** |  | 
**chosen** | **bool** |  | 
**locked** | **bool** |  | 
**fixed** | **bool** |  | 

## Example

```python
from neuland_hub_sdk.models.tenant_cell_out import TenantCellOut

# TODO update the JSON string below
json = "{}"
# create an instance of TenantCellOut from a JSON string
tenant_cell_out_instance = TenantCellOut.from_json(json)
# print the JSON string representation of the object
print(TenantCellOut.to_json())

# convert the object into a dict
tenant_cell_out_dict = tenant_cell_out_instance.to_dict()
# create an instance of TenantCellOut from a dict
tenant_cell_out_from_dict = TenantCellOut.from_dict(tenant_cell_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


