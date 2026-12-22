# EntraGroupSearchOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**Array&lt;EntraGroupOut&gt;**](EntraGroupOut.md) | Groups of all read directories. | [default to undefined]
**next** | **string** |  | [default to undefined]
**directories** | [**Array&lt;EntraDirectoryStatusOut&gt;**](EntraDirectoryStatusOut.md) | Status of each directory read for this page. | [optional] [default to undefined]

## Example

```typescript
import { EntraGroupSearchOut } from '@neulandai/neuland-hub-sdk';

const instance: EntraGroupSearchOut = {
    items,
    next,
    directories,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
