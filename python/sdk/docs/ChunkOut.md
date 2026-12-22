# ChunkOut

One match, mirroring nnext's ``_MatchBase`` (all non-null by contract).  Group-specific fields pass through unchanged rather than being enumerated here — ``page_num``/``num_pages`` for documents, ``timestamp_start``/ ``timestamp_end`` for audio+video, ``char_start``/``line_start``/``caption`` for the rest — so a new group in nnext needs no change on this side. Validating the common block means a contract drift fails loudly instead of silently returning empty chunks.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**collection_id** | **str** |  | 
**write_id** | **str** |  | 
**file_path** | **str** |  | 
**chunk_text** | **str** |  | 
**file_id** | **str** |  | 
**chunk_idx** | **int** |  | 
**score** | **float** |  | 
**file_group** | **str** |  | 

## Example

```python
from neuland_hub_sdk.models.chunk_out import ChunkOut

# TODO update the JSON string below
json = "{}"
# create an instance of ChunkOut from a JSON string
chunk_out_instance = ChunkOut.from_json(json)
# print the JSON string representation of the object
print(ChunkOut.to_json())

# convert the object into a dict
chunk_out_dict = chunk_out_instance.to_dict()
# create an instance of ChunkOut from a dict
chunk_out_from_dict = ChunkOut.from_dict(chunk_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


