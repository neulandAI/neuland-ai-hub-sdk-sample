# GranteeCandidate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**grantee_type** | **str** |  | 
**grantee_id** | **str** |  | 
**label** | **str** |  | 

## Example

```python
from neuland_hub_sdk.models.grantee_candidate import GranteeCandidate

# TODO update the JSON string below
json = "{}"
# create an instance of GranteeCandidate from a JSON string
grantee_candidate_instance = GranteeCandidate.from_json(json)
# print the JSON string representation of the object
print(GranteeCandidate.to_json())

# convert the object into a dict
grantee_candidate_dict = grantee_candidate_instance.to_dict()
# create an instance of GranteeCandidate from a dict
grantee_candidate_from_dict = GranteeCandidate.from_dict(grantee_candidate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


