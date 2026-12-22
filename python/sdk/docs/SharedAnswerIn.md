# SharedAnswerIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**gate_id** | **str** | The &#x60;interrupt.gate_id&#x60; the answer was picked against. | 
**answer** | [**ClarificationAnswer**](ClarificationAnswer.md) | The answer to this one question. | 

## Example

```python
from neuland_hub_sdk.models.shared_answer_in import SharedAnswerIn

# TODO update the JSON string below
json = "{}"
# create an instance of SharedAnswerIn from a JSON string
shared_answer_in_instance = SharedAnswerIn.from_json(json)
# print the JSON string representation of the object
print(SharedAnswerIn.to_json())

# convert the object into a dict
shared_answer_in_dict = shared_answer_in_instance.to_dict()
# create an instance of SharedAnswerIn from a dict
shared_answer_in_from_dict = SharedAnswerIn.from_dict(shared_answer_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


