# RegionAnnotationIn

A box drawn on an image, a PDF page, one screenful of an HTML page or a stretch of a video, normalized to 0-1.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**label** | **str** |  | 
**file_name** | **str** |  | 
**workspace_path** | **str** |  | 
**page** | **int** |  | [optional] 
**rect** | **List[object]** |  | 
**t_start** | **float** |  | [optional] 
**t_end** | **float** |  | [optional] 
**viewport_width** | **int** |  | [optional] 
**viewport_height** | **int** |  | [optional] 
**scroll_y** | **int** |  | [optional] 
**render_path** | **str** |  | [optional] 

## Example

```python
from neuland_hub_sdk.models.region_annotation_in import RegionAnnotationIn

# TODO update the JSON string below
json = "{}"
# create an instance of RegionAnnotationIn from a JSON string
region_annotation_in_instance = RegionAnnotationIn.from_json(json)
# print the JSON string representation of the object
print(RegionAnnotationIn.to_json())

# convert the object into a dict
region_annotation_in_dict = region_annotation_in_instance.to_dict()
# create an instance of RegionAnnotationIn from a dict
region_annotation_in_from_dict = RegionAnnotationIn.from_dict(region_annotation_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


