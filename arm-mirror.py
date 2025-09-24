import os

from src.osim_schema import (
    Groups,
    Objects,
)
from src.osim_splicer.io import read_opensim_doc, write_opensim_doc_full
from src.osim_splicer.knife import find_by_name
from src.osim_splicer.mirror import (
    apply_signs,
    flip_first_number_sign,
    flip_signs_in_string,
    rename_mesh,
    rename_mesh_file,
    reverse_num_string,
)

# Making the left arm from the right arm

models_dir = "models"
output_dir = "output"
arm_model_name = "das3_v40600"
suffix = "left_mirror"
ext_osim = "osim"
arm_model_path = os.path.join(models_dir, f"{arm_model_name}.{ext_osim}")
# Parse XML
arm_doc = read_opensim_doc(arm_model_path)

if arm_model := arm_doc.model:
    # Modify
    new_model_name = f"{arm_model_name}_{suffix}"
    arm_model.name = new_model_name
    # Clear Muscles and Forces
    if force_set := arm_model.force_set:
        force_set.objects = Objects()
        force_set.groups = Groups()
    if probe_set := arm_model.probe_set:
        probe_set.objects = Objects()
    # Clear defaults block
    arm_model.defaults = None

    # Mirror existing arm

    # Bodies
    if arm_body_set := arm_model.body_set:
        if arm_body_objects := arm_body_set.objects:
            for arm_body in arm_body_objects.body:
                if arm_body_name := arm_body.name:
                    if arm_body_name == "thorax":
                        continue  # Skip 'thorax'
                    if arm_body_name.endswith("r"):
                        new_name = rename_mesh(arm_body_name)
                    else:
                        new_name = f"{arm_body_name}_l"

                mesh_name = f"{arm_body_name}_geom_1"
                frame_name = f"{arm_body_name}_geom_frame_1"
                print(f"Starting: {mesh_name} and {frame_name}")
                if arm_body.attached_geometry:
                    # print(arm_body.attached_geometry)
                    found_mesh = find_by_name(
                        arm_body.attached_geometry.mesh, mesh_name
                    )
                    if found_mesh:
                        print(f"    Found mesh: {found_mesh.name}")
                        if found_mesh.name:
                            new_mesh_name = rename_mesh(found_mesh.name)
                        print(f"    - {new_mesh_name}")
                        if found_mesh.mesh_file:
                            found_mesh.mesh_file = rename_mesh_file(
                                found_mesh.mesh_file
                            )
                            print(found_mesh.mesh_file)
                            if ".vtp" in found_mesh.mesh_file:
                                found_mesh.mesh_file = found_mesh.mesh_file.replace(
                                    ".vtp", ".obj"
                                )
                            found_mesh.name = new_mesh_name
                # print('\nFinished with attached geometry!\n')
                if arm_body.components:
                    found_frame = find_by_name(
                        arm_body.components.physical_offset_frame, frame_name
                    )
                    if found_frame:
                        print(f"    Found frame: {found_frame.name}")
                        found_frame_name = found_frame.name
                        if found_frame_name:
                            new_found_frame = rename_mesh(found_frame_name)
                        print(f"    - {new_found_frame}")
                        if (
                            found_frame_name == "hand_r_geom_frame_1"
                            and found_frame.translation
                        ):
                            found_frame.translation = apply_signs(
                                "+ + +", found_frame.translation
                            )
                            print("found hand")
                        if (
                            found_frame_attached_geometry
                            := found_frame.attached_geometry
                        ):
                            found_mesh = find_by_name(
                                found_frame_attached_geometry.mesh, mesh_name
                            )
                            if found_mesh:
                                print(f"    Found mesh: {found_mesh.name}")
                                if found_mesh.name:
                                    new_mesh_name = rename_mesh(found_mesh.name)
                                print(f"    - {new_mesh_name}")
                                if found_mesh.mesh_file:
                                    found_mesh.mesh_file = rename_mesh_file(
                                        found_mesh.mesh_file
                                    )
                                    if ".vtp" in found_mesh.mesh_file:
                                        found_mesh.mesh_file = (
                                            found_mesh.mesh_file.replace(".vtp", ".obj")
                                        )
                                    found_mesh.name = new_mesh_name
                                    # Fix the center of masses
            com_bodies = [
                "clavicle_r",
                "scapula_r",
                "humerus_r",
                "ulna_r",
                "radius_r",
            ]

            for body_name in com_bodies:
                found_body = find_by_name(arm_body_objects.body, body_name)
                if found_body and found_body.mass_center:
                    print(f"Fixing center of mass for: {found_body.name}")
                    found_body.mass_center = flip_first_number_sign(
                        found_body.mass_center
                    )

        # Joints
        if arm_joint_set := arm_model.joint_set:
            if arm_joint_objects := arm_joint_set.objects:
                # Reset signs on SC joint
                joint_name = "sc1"
                coordinate_name = "SC_y"
                frame_name = "thorax_offset"

                found_joint = find_by_name(arm_joint_objects.custom_joint, joint_name)
                if found_joint:
                    print(f"Found joint: {found_joint.name}")
                    if found_joint_coordinates := found_joint.coordinates:
                        found_coordinate = find_by_name(
                            found_joint_coordinates.coordinate, coordinate_name
                        )
                        if (
                            found_coordinate
                            and found_coordinate.default_value
                            and found_coordinate.range
                        ):
                            found_coordinate.default_value = (
                                -found_coordinate.default_value
                            )
                            found_coordinate.range = flip_signs_in_string(
                                reverse_num_string(found_coordinate.range)
                            )
                        if found_joint_frames := found_joint.frames:
                            found_frame = find_by_name(
                                found_joint_frames.physical_offset_frame, frame_name
                            )
                            if found_frame and found_frame.translation:
                                signs = "- - +"
                                found_frame.translation = apply_signs(
                                    signs, found_frame.translation
                                )
                                print(found_frame.translation)
                else:
                    print(f"Joint '{joint_name}' not found.")

                # Reset signs on AC_y joint
                joint_name = "ac1"
                coordinate_name = "AC_y"
                frame_name = "clavicle_r_offset"

                found_joint = find_by_name(arm_joint_objects.custom_joint, joint_name)
                if found_joint:
                    if found_joint_coordinates := found_joint.coordinates:
                        print(f"Found joint: {found_joint.name}")
                        found_coordinate = find_by_name(
                            found_joint_coordinates.coordinate, coordinate_name
                        )
                        if (
                            found_coordinate
                            and found_coordinate.default_value
                            and found_coordinate.range
                        ):
                            print(found_coordinate)
                            found_coordinate.default_value = (
                                -found_coordinate.default_value
                            )
                            found_coordinate.range = flip_signs_in_string(
                                reverse_num_string(found_coordinate.range)
                            )
                        if found_joint_frames := found_joint.frames:
                            print("Found joint frames!")
                            found_frame = find_by_name(
                                found_joint_frames.physical_offset_frame, frame_name
                            )
                            print(found_joint_frames.physical_offset_frame)
                            print(found_frame)
                            if found_frame and found_frame.translation:
                                found_frame.translation = apply_signs(
                                    "- - +", found_frame.translation
                                )
                                print(found_frame.translation)
                else:
                    print(f"Joint '{joint_name}' not found.")

                joint_coordinate_pairs = [
                    ("sc2", "SC_z"),
                    # ("sc3", "SC_x"),
                    ("ac2", "AC_z"),
                    # ("ac3", "AC_x"),
                    # ("gh1", "GH_y"),
                    ("gh2", "GH_z"),
                    # ("gh3", "GH_yy"),
                ]

                for joint_name, coordinate_name in joint_coordinate_pairs:
                    found_joint = find_by_name(
                        arm_joint_objects.custom_joint, joint_name
                    )
                    if found_joint:
                        print(f"Found joint: {found_joint.name}")
                        if found_joint_coordinates := found_joint.coordinates:
                            found_coordinate = find_by_name(
                                found_joint_coordinates.coordinate, coordinate_name
                            )
                            if (
                                found_coordinate
                                and found_coordinate.default_value
                                and found_coordinate.range
                            ):
                                # print(found_coordinate)
                                found_coordinate.range = flip_signs_in_string(
                                    reverse_num_string(found_coordinate.range)
                                )
                                found_coordinate.default_value = (
                                    -found_coordinate.default_value
                                )

                joint_frame_pairs = [
                    ("gh1", "scapula_r_offset"),
                    ("rc", "radius_r_offset"),
                    ("hu", "humerus_r_offset"),
                    ("ur", "ulna_r_offset"),
                ]
                for joint_name, frame_name in joint_frame_pairs:
                    found_joint = find_by_name(
                        arm_joint_objects.custom_joint, joint_name
                    )
                    if found_joint:
                        print(f"Found joint: {found_joint.name}")
                        if found_joint_frames := found_joint.frames:
                            found_frame = find_by_name(
                                found_joint.frames.physical_offset_frame, frame_name
                            )
                            if found_frame and found_frame.translation:
                                found_frame.translation = apply_signs(
                                    "- - -", found_frame.translation
                                )
                            # print(found_coordinate)

                # For weld joint - make code better
                for joint_name, frame_name in joint_frame_pairs:
                    found_joint_weld = find_by_name(
                        arm_joint_objects.weld_joint, joint_name
                    )
                    if found_joint_weld:
                        print(f"Found joint: {found_joint_weld.name}")
                        if found_joint_weld_frames := found_joint_weld.frames:
                            found_frame = find_by_name(
                                found_joint_weld_frames.physical_offset_frame,
                                frame_name,
                            )
                            if found_frame and found_frame.translation:
                                found_frame.translation = apply_signs(
                                    "- - -", found_frame.translation
                                )
                            # print(found_coordinate)

    # Serialize back
    output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
    write_opensim_doc_full(arm_doc, output_file, arm_model_path)
    print(f"arm mirror finished! wrote {output_file}")
