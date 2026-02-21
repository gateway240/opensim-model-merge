import os

from src.osim_splicer.io import read_opensim_doc, write_opensim_doc_full
from src.osim_splicer.rename import (
    bulk_rename_joints_and_coordinates,
    rename_body_and_references,
)

# Mirror existing arm
rename_body_pairs = [
    # ("hand_r", "hand_r"),
    ("clavicle_1", "clavicle_1_r"),
    ("clavicle_2", "clavicle_2_r"),
    # ("humerus_r", "humerus_r"),
    ("humerus_1", "humerus_1_r"),
    ("humerus_2", "humerus_2_r"),
    # ("radius_r", "radius_r"),
    ("scapula_1", "scapula_1_r"),
    ("scapula_2", "scapula_2_r"),
    # ("scapula_r", "scapula_r"),
    # ("humerus_r", "humerus_r"),
    # Add more
]

rename_joint_pairs = [
    ("sc1", "sc1_r", "SC_y", "SC_r_y"),
    ("sc2", "sc2_r", "SC_z", "SC_r_z"),
    ("sc3", "sc3_r", "SC_x", "SC_r_x"),
    ("rc", "rc_r", "", ""),
    ("ac1", "ac1_r", "AC_y", "AC_r_y"),
    ("ac2", "ac2_r", "AC_z", "AC_r_z"),
    ("ac3", "ac3_r", "AC_x", "AC_r_x"),
    ("gh1", "gh1_r", "GH_y", "GH_r_y"),
    ("gh2", "gh2_r", "GH_z", "GH_r_z"),
    ("gh3", "gh3_r", "GH_yy", "GH_r_yy"),
    ("hu", "hu_r", "EL_x", "EL_r_x"),
    ("ur", "ur_r", "PS_y", "PS_r_y"),
]

models_dir = "models"
output_dir = "output"
arm_model_name = "das3_v40600"
suffix = "right_rename"
ext_osim = "osim"
arm_model_path = os.path.join(models_dir, f"{arm_model_name}.{ext_osim}")

# Parse XML
arm_doc = read_opensim_doc(arm_model_path)

# Modify
new_model_name = f"{arm_model_name}_{suffix}"
if (arm_model := arm_doc.model) is not None:
    arm_model.name = new_model_name

    # Clear defaults block
    arm_model.defaults = None

    for old_name, new_name in rename_body_pairs:
        rename_body_and_references(arm_model, old_name, new_name)

    for (
        old_joint_name,
        new_joint_name,
        old_coord_name,
        new_coord_name,
    ) in rename_joint_pairs:
        bulk_rename_joints_and_coordinates(
            arm_model,
            old_joint_name,
            new_joint_name,
            old_coord_name,
            new_coord_name,
        )

    # Serialize back
    output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
    print(output_file)
    write_opensim_doc_full(arm_doc, output_file, arm_model_path)
