# RegionAnnotationIn

A box drawn on an image, a PDF page, one screenful of an HTML page or a stretch of a video, normalized to 0-1.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **string** |  | [default to undefined]
**label** | **string** |  | [default to undefined]
**file_name** | **string** |  | [default to undefined]
**workspace_path** | **string** |  | [default to undefined]
**page** | **number** |  | [optional] [default to undefined]
**rect** | **Array&lt;any&gt;** |  | [default to undefined]
**t_start** | **number** |  | [optional] [default to undefined]
**t_end** | **number** |  | [optional] [default to undefined]
**viewport_width** | **number** |  | [optional] [default to undefined]
**viewport_height** | **number** |  | [optional] [default to undefined]
**scroll_y** | **number** |  | [optional] [default to undefined]
**render_path** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { RegionAnnotationIn } from '@neulandai/neuland-hub-sdk';

const instance: RegionAnnotationIn = {
    id,
    label,
    file_name,
    workspace_path,
    page,
    rect,
    t_start,
    t_end,
    viewport_width,
    viewport_height,
    scroll_y,
    render_path,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
