# ChunkSearchRequest

A retrieval query. Ranking is nnext's; this is a scoped pass-through.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**query** | **str** |  | 
**top_k** | **int** |  | [optional] [default to 10]
**collection_ids** | **List[str]** | Restrict to these collections; empty searches all readable ones. | [optional] 
**file_groups** | **List[str]** | Restrict by nnext modality — &#39;document&#39;, &#39;text&#39;, &#39;code&#39;, &#39;image&#39;, &#39;audio&#39;, &#39;video&#39;. A file extension such as &#39;pdf&#39; matches nothing. | [optional] 

## Example

```python
from neuland_hub_sdk.models.chunk_search_request import ChunkSearchRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ChunkSearchRequest from a JSON string
chunk_search_request_instance = ChunkSearchRequest.from_json(json)
# print the JSON string representation of the object
print(ChunkSearchRequest.to_json())

# convert the object into a dict
chunk_search_request_dict = chunk_search_request_instance.to_dict()
# create an instance of ChunkSearchRequest from a dict
chunk_search_request_from_dict = ChunkSearchRequest.from_dict(chunk_search_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


