# TenantModelOut

One row of the tenant\'s model list: a platform model or one the tenant added.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **string** | Public id of the catalog model. | [default to undefined]
**name** | **string** |  | [default to undefined]
**description** | **string** |  | [optional] [default to undefined]
**type** | **string** |  | [default to undefined]
**source** | [**ModelSourceEnum**](ModelSourceEnum.md) |  | [default to undefined]
**editable** | **boolean** | True for a model this tenant added itself. | [default to undefined]
**provider** | **string** | Maker of the model, e.g. &#x60;anthropic&#x60;. | [default to undefined]
**hosted_on** | **string** |  | [optional] [default to undefined]
**region** | **string** |  | [optional] [default to undefined]
**data_residency** | **string** |  | [default to undefined]
**gdpr_compliant** | **boolean** |  | [default to undefined]
**tier** | [**ModelTierEnum**](ModelTierEnum.md) |  | [optional] [default to undefined]
**multi_modal** | **boolean** |  | [default to undefined]
**enabled** | **boolean** | Whether the tenant has the model turned on. | [default to undefined]
**is_default** | **boolean** |  | [default to undefined]
**active** | **boolean** | False once an operator took it out of service. | [default to undefined]
**max_tokens** | **number** | Chat-history budget in tokens. | [default to undefined]
**context_window** | **number** |  | [optional] [default to undefined]
**cost_prompt_tokens** | **string** |  | [default to undefined]
**cost_completion_tokens** | **string** |  | [default to undefined]
**cost_cached_tokens** | **string** |  | [optional] [default to undefined]
**cost_audio_per_minute** | **string** |  | [optional] [default to undefined]
**created_at** | **string** |  | [default to undefined]

## Example

```typescript
import { TenantModelOut } from '@neulandai/neuland-hub-sdk';

const instance: TenantModelOut = {
    id,
    name,
    description,
    type,
    source,
    editable,
    provider,
    hosted_on,
    region,
    data_residency,
    gdpr_compliant,
    tier,
    multi_modal,
    enabled,
    is_default,
    active,
    max_tokens,
    context_window,
    cost_prompt_tokens,
    cost_completion_tokens,
    cost_cached_tokens,
    cost_audio_per_minute,
    created_at,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
