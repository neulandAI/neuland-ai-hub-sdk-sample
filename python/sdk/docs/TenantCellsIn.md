# TenantCellsIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cells** | [**List[TenantCell]**](TenantCell.md) |  | 

## Example

```python
from neuland_hub_sdk.models.tenant_cells_in import TenantCellsIn

# TODO update the JSON string below
json = "{}"
# create an instance of TenantCellsIn from a JSON string
tenant_cells_in_instance = TenantCellsIn.from_json(json)
# print the JSON string representation of the object
print(TenantCellsIn.to_json())

# convert the object into a dict
tenant_cells_in_dict = tenant_cells_in_instance.to_dict()
# create an instance of TenantCellsIn from a dict
tenant_cells_in_from_dict = TenantCellsIn.from_dict(tenant_cells_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


