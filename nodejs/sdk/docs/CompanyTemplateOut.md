# CompanyTemplateOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file_type** | [**CompanyTemplateType**](CompanyTemplateType.md) |  | [default to undefined]
**available** | **boolean** | Whether the organization can set one up for this file type. | [default to undefined]
**name** | **string** |  | [optional] [default to undefined]
**published_at** | **string** |  | [optional] [default to undefined]
**version** | **string** |  | [optional] [default to undefined]
**previews** | **Array&lt;string&gt;** | Its sample slides or pages in order, by path. | [optional] [default to undefined]
**setup_chat_id** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { CompanyTemplateOut } from '@neulandai/neuland-hub-sdk';

const instance: CompanyTemplateOut = {
    file_type,
    available,
    name,
    published_at,
    version,
    previews,
    setup_chat_id,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
