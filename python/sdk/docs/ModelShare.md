# ModelShare


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | **str** | Model catalog name; \&quot;Removed model\&quot; for a model deleted since. | 
**messages** | **int** | Messages answered by the model. | 
**share** | **float** | Percent of your messages. | 
**cost** | **float** | Cost of those messages. | 

## Example

```python
from neuland_hub_sdk.models.model_share import ModelShare

# TODO update the JSON string below
json = "{}"
# create an instance of ModelShare from a JSON string
model_share_instance = ModelShare.from_json(json)
# print the JSON string representation of the object
print(ModelShare.to_json())

# convert the object into a dict
model_share_dict = model_share_instance.to_dict()
# create an instance of ModelShare from a dict
model_share_from_dict = ModelShare.from_dict(model_share_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


