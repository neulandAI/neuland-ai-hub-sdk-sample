# ChunkOut

One match, mirroring nnext\'s ``_MatchBase`` (all non-null by contract).  Group-specific fields pass through unchanged rather than being enumerated here — ``page_num``/``num_pages`` for documents, ``timestamp_start``/ ``timestamp_end`` for audio+video, ``char_start``/``line_start``/``caption`` for the rest — so a new group in nnext needs no change on this side. Validating the common block means a contract drift fails loudly instead of silently returning empty chunks.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**collection_id** | **string** |  | [default to undefined]
**write_id** | **string** |  | [default to undefined]
**file_path** | **string** |  | [default to undefined]
**chunk_text** | **string** |  | [default to undefined]
**file_id** | **string** |  | [default to undefined]
**chunk_idx** | **number** |  | [default to undefined]
**score** | **number** |  | [default to undefined]
**file_group** | **string** |  | [default to undefined]

## Example

```typescript
import { ChunkOut } from '@neulandai/neuland-hub-sdk';

const instance: ChunkOut = {
    collection_id,
    write_id,
    file_path,
    chunk_text,
    file_id,
    chunk_idx,
    score,
    file_group,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
