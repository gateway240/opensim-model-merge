import os

from src.osim_splicer.io import read_opensim_doc, write_opensim_doc_full
from src.osim_splicer.knife import delete_force_set

models_dir = "models"
output_dir = "output"
base_model_name = "gait2392_thelen2003muscle"
suffix = "no_muscles"
ext_osim = "osim"
base_model = os.path.join(models_dir, f"{base_model_name}.{ext_osim}")

# Parse XML
opensim_doc = read_opensim_doc(base_model)

# Modify
new_model_name = f"{base_model_name}_{suffix}"
if (opensim_model := opensim_doc.model) is not None:
    opensim_model.name = new_model_name
    # Clear Muscles and Forces
    delete_force_set(opensim_model)

    # Serialize back
    output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
    write_opensim_doc_full(opensim_doc, output_file, base_model)
