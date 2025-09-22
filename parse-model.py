import os

from src.osim_splicer.io import read_opensim_doc, write_opensim_doc_full

models_dir = "models"
output_dir = "output"
base_model_name = "gait2392_thelen2003muscle_v40600"
# base_model_name = "gait2392_millard2012muscle"
ext_osim = "osim"
base_model = os.path.join(models_dir, f"{base_model_name}.{ext_osim}")


opensim_doc = read_opensim_doc(base_model)
if (model := opensim_doc.model) is not None:
    model.name = "new_model"
    # Clear Muscles and Forces
    # if force_set := model.force_set:
    #     force_set.objects = Objects()
    #     force_set.groups = Groups()
    # if probe_set := model.probe_set:
    #     probe_set.objects = Objects()

    output_file = os.path.join(output_dir, f"{base_model_name}-output.{ext_osim}")
    print(output_file)
    write_opensim_doc_full(opensim_doc, output_file, base_model)
