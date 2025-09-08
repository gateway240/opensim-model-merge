# opensim-model-merge

Schema generation: https://www.freeformatter.com/xsd-generator.html#before-output
Use `Venitian Blinds` approach

```
 xsdata generate ./models/gait2392_millard2012muscle.osim
 xsdata generate ./models/gait2392_thelen2003muscle.osim  -p osim_model
 xsdata generate ./models/opensack_with_markers.osim
 xsdata generate models --recursive -p osim_schema --extensions osim

``` 