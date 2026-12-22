# ChunkSearchRequest

A retrieval query. Ranking is nnext\'s; this is a scoped pass-through.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**query** | **string** |  | [default to undefined]
**top_k** | **number** |  | [optional] [default to 10]
**collection_ids** | **Array&lt;string&gt;** | Restrict to these collections; empty searches all readable ones. | [optional] [default to undefined]
**file_groups** | **Array&lt;string&gt;** | Restrict by nnext modality — \&#39;document\&#39;, \&#39;text\&#39;, \&#39;code\&#39;, \&#39;image\&#39;, \&#39;audio\&#39;, \&#39;video\&#39;. A file extension such as \&#39;pdf\&#39; matches nothing. | [optional] [default to undefined]

## Example

```typescript
import { ChunkSearchRequest } from '@neulandai/neuland-hub-sdk';

const instance: ChunkSearchRequest = {
    query,
    top_k,
    collection_ids,
    file_groups,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
