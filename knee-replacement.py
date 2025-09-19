import os

from src.osim_schema import (
    Groups,
    Objects,
)
from src.osim_splicer.io import read_opensim_doc, write_opensim_doc
from src.osim_splicer.knife import extend_objects, remove_custom_joint_by_name

models_dir = "models"
output_dir = "output"
base_model_name = "gait2392_thelen2003muscle"
knee_model_name = "Lerner_knee_left"
suffix = "Lerner_knee_left"
ext_osim = "osim"
base_model = os.path.join(models_dir, f"{base_model_name}.{ext_osim}")
knee_model_path = os.path.join(models_dir, f"{knee_model_name}.{ext_osim}")

# Parse XML
base_doc = read_opensim_doc(base_model)
knee_doc = read_opensim_doc(knee_model_path)

if (opensim_model := base_doc.model) is not None and (knee_model := knee_doc.model):
    # Rename model
    new_model_name = f"{base_model_name}_{suffix}"
    opensim_model.name = new_model_name

    # Clear forces
    if force_set := opensim_model.force_set:
        force_set.objects = Objects()
        force_set.groups = Groups()

    # Remove old knee joint
    joint_name = "knee_l"
    remove_custom_joint_by_name(opensim_model, joint_name)

    # Add new knee components
    # Bodies
    base_body_set = getattr(opensim_model, "body_set", None)
    knee_body_set = getattr(knee_model, "body_set", None)

    if base_body_set and knee_body_set:
        base_bodies = getattr(base_body_set.objects, "body", [])
        knee_bodies = getattr(knee_body_set.objects, "body", [])
        base_bodies.extend(knee_bodies)

    # Joints
    base_joint_set = getattr(opensim_model, "joint_set", None)
    knee_joint_set = getattr(knee_model, "joint_set", None)

    if base_joint_set and knee_joint_set:
        base_joint_objects = getattr(base_joint_set, "objects", None)
        knee_joint_objects = getattr(knee_joint_set, "objects", None)
        if base_joint_objects and knee_joint_objects:
            extend_objects(base_joint_objects, knee_joint_objects)

    # Constraints
    base_constraint_set = getattr(opensim_model, "constraint_set", None)
    knee_constraint_set = getattr(knee_model, "constraint_set", None)

    if base_constraint_set and knee_constraint_set:
        base_constraints = getattr(base_constraint_set, "objects", None)
        knee_constraints = getattr(knee_constraint_set, "objects", None)
        if base_constraints and knee_constraints:
            extend_objects(base_constraints, knee_constraints)

    # Write new model to file
    output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
    write_opensim_doc(base_doc, output_file)
    print("Knee replacement finished!")

else:
    print("Could not load both base and knee models.")
