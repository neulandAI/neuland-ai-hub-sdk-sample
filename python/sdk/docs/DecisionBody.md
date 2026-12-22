# DecisionBody


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**verdict** | **str** |  | 
**shown_hash** | **str** |  | 
**answer** | **str** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.decision_body import DecisionBody

# TODO update the JSON string below
json = "{}"
# create an instance of DecisionBody from a JSON string
decision_body_instance = DecisionBody.from_json(json)
# print the JSON string representation of the object
print(DecisionBody.to_json())

# convert the object into a dict
decision_body_dict = decision_body_instance.to_dict()
# create an instance of DecisionBody from a dict
decision_body_from_dict = DecisionBody.from_dict(decision_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


