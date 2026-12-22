# UsageRow


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cost** | **number** | Total cost. | [default to undefined]
**total_tokens** | **number** | Total tokens. | [default to undefined]
**prompt_tokens** | **number** | Prompt tokens. | [default to undefined]
**completion_tokens** | **number** | Completion tokens. | [default to undefined]
**requests** | **number** | Number of usage records. | [default to undefined]
**cached_prompt_tokens** | **number** | Prompt tokens read from the provider cache. | [optional] [default to 0]
**cache_creation_tokens** | **number** | Prompt tokens written to the provider cache. | [optional] [default to 0]
**reasoning_tokens** | **number** | Reasoning tokens, already included in completion_tokens. | [optional] [default to 0]
**group** | [**{ [key: string]: ResponseAuthGetEntraGroupsValue; }**](ResponseAuthGetEntraGroupsValue.md) | Dimension values for this group, keyed by dimension name. A null value means the dimension was unattributed for these rows. | [default to undefined]
**bucket** | **string** |  | [optional] [default to undefined]
**entities** | [**{ [key: string]: EntitiesValue; }**](EntitiesValue.md) | Public id of the row\&#39;s assistant and project, keyed by dimension like group; null where group is null. | [optional] [default to undefined]

## Example

```typescript
import { UsageRow } from '@neulandai/neuland-hub-sdk';

const instance: UsageRow = {
    cost,
    total_tokens,
    prompt_tokens,
    completion_tokens,
    requests,
    cached_prompt_tokens,
    cache_creation_tokens,
    reasoning_tokens,
    group,
    bucket,
    entities,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
