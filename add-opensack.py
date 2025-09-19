import os

from src.osim_splicer.io import read_opensim_doc, write_opensim_doc
from src.osim_splicer.knife import extend_objects, rotate_joint_frame_orientation

models_dir = "models"
output_dir = "output"
base_model_name = "gait2392_thelen2003muscle"
base_opensack_name = "opensack_with_markers"
# base_model_name = "gait2392_millard2012muscle"
ext_osim = "osim"
opensack_model_path = os.path.join(models_dir, f"{base_opensack_name}.{ext_osim}")
base_model_path = os.path.join(models_dir, f"{base_model_name}.{ext_osim}")

# Parse XML
opensim_doc = read_opensim_doc(base_model_path)
opensack_doc = read_opensim_doc(opensack_model_path)

if (opensim_model := opensim_doc.model) is not None and (
    opensack_model := opensack_doc.model
):
    # Modify
    new_model_name = f"{base_model_name}_{base_opensack_name}"
    opensim_model.name = new_model_name
    if (model_body_set := opensim_model.body_set) is not None and (
        sack_body_set := opensack_model.body_set
    ) is not None:
        if (model_objects := model_body_set.objects) is not None and (
            sack_objects := sack_body_set.objects
        ) is not None:
            opensack_body_set = sack_objects.body
            model_objects.body.extend(opensack_body_set)

            # Rotate the pelvis
            rotate_joint_frame_orientation(
                model=opensim_model,
                joint_name="ground_pelvis",
                frame_name="pelvis_offset",
                orientation_str="0 1.5707962512969971 0",
            )
            if (model_joints := opensim_model.joint_set) is not None and (
                sack_joints := opensack_model.joint_set
            ) is not None:
                # Merge the joint set
                if (joint_objects := model_joints.objects) is not None and (
                    sack_joint_objects := sack_joints.objects
                ) is not None:
                    extend_objects(joint_objects, sack_joint_objects)

            # Serialize back
            output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
            write_opensim_doc(opensim_doc, output_file)
