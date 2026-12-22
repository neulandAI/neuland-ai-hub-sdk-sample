# ChunkSearchResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**chunks** | [**List[ChunkOut]**](ChunkOut.md) |  | 

## Example

```python
from neuland_hub_sdk.models.chunk_search_response import ChunkSearchResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ChunkSearchResponse from a JSON string
chunk_search_response_instance = ChunkSearchResponse.from_json(json)
# print the JSON string representation of the object
print(ChunkSearchResponse.to_json())

# convert the object into a dict
chunk_search_response_dict = chunk_search_response_instance.to_dict()
# create an instance of ChunkSearchResponse from a dict
chunk_search_response_from_dict = ChunkSearchResponse.from_dict(chunk_search_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


