# AssistantCatalogModelOut

The model a catalog item brings, readable before installing it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**llm_catalog_public_id** | **string** |  | [optional] [default to undefined]
**name** | **string** |  | [optional] [default to undefined]
**available** | **boolean** | Whether the caller may use the model. Install keeps it only then; otherwise the installed agent gets the caller\&#39;s default model. | [default to undefined]

## Example

```typescript
import { AssistantCatalogModelOut } from '@neulandai/neuland-hub-sdk';

const instance: AssistantCatalogModelOut = {
    llm_catalog_public_id,
    name,
    available,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
