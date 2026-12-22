# TenantDomainOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**domain** | **str** |  | 
**status** | **str** | &#x60;lapsed&#x60;: the TXT record failed repeated nightly checks; the domain becomes unverified 14 days after &#x60;lapsed_at&#x60;. | 
**verified_at** | **datetime** |  | 
**verified_via** | **str** |  | 
**check_failures** | **int** | Consecutive failed nightly re-checks. | 
**last_checked_at** | **datetime** |  | 
**lapsed_at** | **datetime** |  | 
**record_name** | **str** | DNS name to publish the TXT record at. | 
**record_value** | **str** | TXT value proving ownership. | 

## Example

```python
from neuland_hub_sdk.models.tenant_domain_out import TenantDomainOut

# TODO update the JSON string below
json = "{}"
# create an instance of TenantDomainOut from a JSON string
tenant_domain_out_instance = TenantDomainOut.from_json(json)
# print the JSON string representation of the object
print(TenantDomainOut.to_json())

# convert the object into a dict
tenant_domain_out_dict = tenant_domain_out_instance.to_dict()
# create an instance of TenantDomainOut from a dict
tenant_domain_out_from_dict = TenantDomainOut.from_dict(tenant_domain_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


