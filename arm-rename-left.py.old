import os

from src.osim_splicer.io import read_opensim_doc, write_opensim_doc_full
from src.osim_splicer.rename import (
    bulk_rename_joints_and_coordinates,
    rename_body_and_references,
)

# Mirror existing arm
rename_body_pairs = [
    ("clavicle_1", "clavicle_1_l"),
    ("clavicle_2", "clavicle_2_l"),
    ("clavicle_r", "clavicle_l"),
    ("scapula_1", "scapula_1_l"),
    ("scapula_2", "scapula_2_l"),
    ("scapula_r", "scapula_l"),
    ("humerus_r", "humerus_l"),
    ("humerus_1", "humerus_1_l"),
    ("humerus_2", "humerus_2_l"),
    ("radius_r", "radius_l"),
    ("ulna_r", "ulna_l"),
    ("hand_r", "hand_l"),
    # Add more
]

rename_joint_pairs = [
    ("sc1", "sc1_l", "SC_y", "SC_l_y"),
    ("sc2", "sc2_l", "SC_z", "SC_l_z"),
    ("sc3", "sc3_l", "SC_x", "SC_l_x"),
    ("rc", "rc_l", "", ""),
    ("ac1", "ac1_l", "AC_y", "AC_l_y"),
    ("ac2", "ac2_l", "AC_z", "AC_l_z"),
    ("ac3", "ac3_l", "AC_x", "AC_l_x"),
    ("gh1", "gh1_l", "GH_y", "GH_l_y"),
    ("gh2", "gh2_l", "GH_z", "GH_l_z"),
    ("gh3", "gh3_l", "GH_yy", "GH_l_yy"),
    ("hu", "hu_l", "EL_x", "EL_l_x"),
    ("ur", "ur_l", "PS_y", "PS_l_y"),
]

models_dir = "models"
output_dir = "output"
arm_model_name = "das3_v40600_left_mirror"
suffix = "rename"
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
