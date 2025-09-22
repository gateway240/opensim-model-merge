import os

from src.osim_schema import (
    Groups,
    Objects,
)
from src.osim_splicer.io import read_opensim_doc, write_opensim_doc
from src.osim_splicer.knife import extend_objects, find_by_name

models_dir = "models"
output_dir = "output"
base_model_name = "gait2392_thelen2003muscle"
arm_model_name = "das3_v40600"
suffix = "das_arm_right"
ext_osim = "osim"
base_model = os.path.join(models_dir, f"{base_model_name}.{ext_osim}")
arm_model_path = os.path.join(models_dir, f"{arm_model_name}.{ext_osim}")
# Parse XML

opensim_doc = read_opensim_doc(base_model)
arm_doc = read_opensim_doc(arm_model_path)

if (opensim_model := opensim_doc.model) is not None and (arm_model := arm_doc.model):
    # Modify
    new_model_name = f"{base_model_name}_{suffix}"
    opensim_model.name = new_model_name

    # Clear Muscles and Forces
    if force_set := opensim_model.force_set:
        force_set.objects = Objects()
        force_set.groups = Groups()
    if probe_set := opensim_model.probe_set:
        probe_set.objects = Objects()
    # Clear defaults block
    opensim_model.defaults = None

    if (osim_body_set := opensim_model.body_set) and (
        osim_joint_set := opensim_model.joint_set
    ):
        if (osim_body_objects := osim_body_set.objects) and (
            osim_joint_objects := osim_joint_set.objects
        ):
            # Remove old torso - gait2392 has no arms!
            torso_name = "torso"
            found_torso = find_by_name(osim_body_objects.body, torso_name)
            if found_torso:
                print(f"Found torso: {found_torso.name}")
                osim_body_objects.body.remove(found_torso)
                print("Removed old torso!")

            # Insert new arm

            # Arm Bodies
            if arm_body_set := arm_model.body_set:
                if arm_body_objects := arm_body_set.objects:
                    osim_body_objects.body.extend(arm_body_objects.body)

                    # Splice the new torso on properly
                    # Rename thorax to torso
                    thorax_name = "thorax"
                    found_thorax = find_by_name(arm_body_objects.body, thorax_name)
                    if found_thorax:
                        print(f"Found thorax: {found_thorax.name}")
                        found_thorax.name = torso_name
                        print("Renamed thorax to torso!")

            if arm_joint_set := arm_model.joint_set:
                if arm_joint_objects := arm_joint_set.objects:
                    # Remove old base joint
                    joint_name = "base"
                    found_joint = find_by_name(arm_joint_objects.weld_joint, joint_name)

                    if found_joint:
                        print(f"Found joint: {found_joint.name}")
                        arm_joint_objects.weld_joint.remove(found_joint)
                        print(f"Removed old {found_joint.name} joint!")
                    else:
                        print(f"Joint '{joint_name}' not found.")

                    # Update torso connections for sc1
                    joint_name = "sc1"
                    frame_name = "thorax_offset"

                    found_sc1 = find_by_name(arm_joint_objects.custom_joint, joint_name)

                    if found_sc1:
                        print(f"Found joint: {found_sc1.name}")
                        if sc1_frames := found_sc1.frames:
                            found_sc1_frames = find_by_name(
                                sc1_frames.physical_offset_frame, frame_name
                            )
                            if found_sc1_frames:
                                print(f"Found frame: {found_sc1_frames.name}")
                                found_sc1_frames.socket_parent = "/bodyset/torso"
                    else:
                        print(f"Joint '{joint_name}' not found.")

                    # Joints
                    extend_objects(osim_joint_objects, arm_joint_objects)

                    # Fix torso positioning for new torso
                    joint_name = "back"
                    frame_name = "torso_offset"

                    found_back = find_by_name(
                        osim_joint_objects.custom_joint, joint_name
                    )

                    if found_back:
                        print(f"Found joint: {found_back.name}")
                        if back_frames := found_back.frames:
                            found_back_frame = find_by_name(
                                back_frames.physical_offset_frame, frame_name
                            )
                            if found_back_frame:
                                print(f"Found frame: {found_back_frame.name}")
                                found_back_frame.translation = "0 -0.4 0"
                                found_back_frame.orientation = "0 1.5707962512969971 0"
                    else:
                        print(f"Joint '{joint_name}' not found.")

        # Serialize back
        output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
        write_opensim_doc(opensim_doc, output_file)
        print("arm replacement finished!")
