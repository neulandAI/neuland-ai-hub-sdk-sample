# StartBody

`request_id` is the page\'s own id for one click, so a retry starts nothing new. nnext refuses `text` and `input` together; neither is a start with no request text.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **string** |  | [default to undefined]
**text** | **string** |  | [optional] [default to undefined]
**input** | **{ [key: string]: any; }** |  | [optional] [default to undefined]

## Example

```typescript
import { StartBody } from '@neulandai/neuland-hub-sdk';

const instance: StartBody = {
    request_id,
    text,
    input,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
