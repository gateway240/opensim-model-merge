import argparse
import os
import pathlib
from decimal import Decimal

from src.osim_schema import CustomJoint, Groups, Objects
from src.osim_splicer.configuration import Configuration
from src.osim_splicer.io import read_opensim_doc, write_opensim_doc_full
from src.osim_splicer.knife import find_by_name
from src.osim_splicer.mirror import (
    apply_signs,
    flip_first_number_sign,
    flip_signs_in_string,
    reverse_num_string,
)
from src.osim_splicer.rename import (
    rename_body_and_references,
    rename_joint_and_coordinates,
)


def rename_model(config: Configuration) -> str:
    osim_config = config.osim_model_config
    geo_config = config.geometry_config
    input_path = os.path.join(osim_config.input_dir, osim_config.model.source)
    # Parse XML
    osim_doc = read_opensim_doc(input_path)

    # Modify
    model_filename = pathlib.Path(osim_config.model.dest)
    new_model_name = model_filename.stem
    new_model_name = new_model_name.replace("_mirrored", "")
    if (osim_model := osim_doc.model) is not None:
        osim_model.name = new_model_name

        # Clear defaults block
        osim_model.defaults = None

        for rename_body in osim_config.bodies:
            rename_body_and_references(osim_model, rename_body, geo_config)

        for rename_joint in osim_config.joints:
            rename_joint_and_coordinates(osim_model, rename_joint)

        # Serialize back
        output_file = os.path.join(
            osim_config.output_dir, f"{new_model_name}{model_filename.suffix}"
        )
        print(f"Writing updated model to: {output_file}")
        write_opensim_doc_full(osim_doc, output_file, input_path)
        return output_file


def flip_sides(dest: str) -> str:
    result = dest
    if dest.startswith("r_"):
        result = dest.replace("r_", "l_")
    elif "_r" in dest:
        result = dest.replace("_r", "_l")
    print(f"[INFO] Flipping {dest} => {result}")
    return result


def flip_config(config: Configuration, new_model: str) -> None:
    osim_config = config.osim_model_config
    geo_config = config.geometry_config
    filename = pathlib.Path(new_model)
    osim_config.input_dir = str(filename.parent)
    osim_config.model.source = filename.name
    osim_config.model.dest = f"{flip_sides(filename.stem)}{filename.suffix}"
    # Geometry
    for file in geo_config.files:
        if file.sided:
            file.dest = flip_sides(file.dest)

    # Bodies
    for body in osim_config.bodies:
        if body.sided:
            body.dest = flip_sides(body.dest)

    # Joints
    for joint in osim_config.joints:
        joint.dest = flip_sides(joint.dest)
        for coord in joint.coordinates:
            coord.dest = flip_sides(coord.dest)


def mirror_model(config: Configuration) -> str | None:
    osim_config = config.osim_model_config
    input_path = os.path.join(osim_config.input_dir, osim_config.model.source)
    # Parse XML
    osim_doc = read_opensim_doc(input_path)
    model_filename = pathlib.Path(osim_config.model.dest)
    new_model_name = f"{model_filename.stem}_mirrored"
    if not (osim_model := osim_doc.model):
        print("[ERROR] osim model is None")
        return None
    osim_model.name = new_model_name

    # Clear defaults block
    osim_model.defaults = None
    # Clear Muscles and Forces
    if force_set := osim_model.force_set:
        if osim_config.clear_forces:
            print(f"[INFO] Clearing force set for {new_model_name}")
            force_set.objects = Objects()
            force_set.groups = Groups()
    if constraint_set := osim_model.constraint_set:
        print(f"[INFO] Clearing constraint set for {new_model_name}")
        constraint_set.objects = Objects()
    if probe_set := osim_model.probe_set:
        if osim_config.clear_probes:
            print(f"[INFO] Clearing probe set for {new_model_name}")
            probe_set.objects = Objects()

    if not (body_set := osim_model.body_set):
        print("[ERROR] body_set is None")
        return None
    if not (body_objects := body_set.objects):
        print("[ERROR] body_set.objects is None")
        return None

    for body in osim_config.bodies:
        found_body = find_by_name(body_objects.body, body.source)
        if found_body:
            if body.fix_com and found_body.mass_center:
                found_body.mass_center = flip_first_number_sign(found_body.mass_center)
                print(
                    f"    [INFO] Updated center of mass for {found_body.name} with {found_body.mass_center}"
                )
            if body.translation and body.frame_name and found_body.components:
                found_frame = find_by_name(
                    found_body.components.physical_offset_frame, body.frame_name
                )
                if found_frame and found_frame.translation:
                    found_frame.translation = apply_signs(
                        body.translation, found_frame.translation
                    )
                    print(
                        f"    [INFO] Updated frame: {found_frame.name} with {body.translation} to {found_frame.translation}"
                    )

    # Joints
    if not (joint_set := osim_model.joint_set):
        print("[ERROR] joint_set is None")
        return None
    if not (joint_objects := joint_set.objects):
        print("[ERROR] joint_set.objects is None")
        return None
    # Reset signs on SC joint

    # config_coordinates = [RenameSimple(source=joint.source,dest=joint.dest) for joint in osim_config.joints]
    for config_joint in osim_config.joints:
        print(f"[INFO] Checking joint {config_joint.source}")
        found_joint = find_by_name(
            joint_objects.custom_joint
            + joint_objects.weld_joint
            + joint_objects.scapulothoracic_joint,
            config_joint.source,
        )
        if found_joint:
            if config_joint.frame_name:
                if config_joint.translation or config_joint.orientation:
                    print(f"    [INFO] Updating joint frame {config_joint.frame_name}")
                    if found_joint_frames := found_joint.frames:
                        found_frame = find_by_name(
                            found_joint_frames.physical_offset_frame,
                            config_joint.frame_name,
                        )
                        if found_frame:
                            if config_joint.translation and found_frame.translation:
                                signs = config_joint.translation
                                print(
                                    f"    [INFO] Updating {found_frame.name} translation {found_frame.translation}"
                                )
                                found_frame.translation = apply_signs(
                                    signs, found_frame.translation
                                )
                                print(
                                    f"    [INFO] Updated {found_frame.name} translation with signs: {signs} => {found_frame.translation}"
                                )
                            if config_joint.orientation and found_frame.orientation:
                                orientation = config_joint.orientation
                                print(
                                    f"    [INFO] Updating {found_frame.name} orientation {found_frame.orientation}"
                                )
                                found_frame.orientation = orientation
                            print(
                                f"    [INFO] Updated {found_frame.name} orientation => {found_frame.orientation}"
                            )
            for coord in config_joint.coordinates:
                print(f"[INFO] Checking coordinate {coord.source}")
                if not isinstance(found_joint, CustomJoint):
                    continue
                if found_joint_coordinates := found_joint.coordinates:
                    found_coordinate = find_by_name(
                        found_joint_coordinates.coordinate, coord.source
                    )
                    if found_coordinate:
                        if (
                            found_coordinate.default_value is not None
                            and coord.default_value
                        ):
                            print(
                                f"    [INFO] Updating default_value {found_coordinate.name} default_value: {found_coordinate.default_value}"
                            )
                            if coord.default_value == "-":
                                found_coordinate.default_value = (
                                    -found_coordinate.default_value
                                )
                            else:
                                found_coordinate.default_value = Decimal(
                                    coord.default_value
                                )
                            print(
                                f"    [INFO] Updated default_value {found_coordinate.name} default_value: {found_coordinate.default_value}"
                            )
                        if found_coordinate.range and coord.range:
                            print(
                                f"    [INFO] Updating coordinate {found_coordinate.name} range: {found_coordinate.range}"
                            )
                            if coord.range == "flip_reverse":
                                found_coordinate.range = flip_signs_in_string(
                                    reverse_num_string(found_coordinate.range)
                                )
                            elif coord.range == "reverse":
                                found_coordinate.range = reverse_num_string(
                                    found_coordinate.range
                                )

                            print(
                                f"    [INFO] Updated coordinate {found_coordinate.name} range: {found_coordinate.range}"
                            )
    # Serialize back
    output_file = os.path.join(
        osim_config.output_dir, f"{new_model_name}{model_filename.suffix}"
    )
    print(f"[INFO] Writing updated model to: {output_file}")
    write_opensim_doc_full(osim_doc, output_file, input_path)
    return output_file


def main() -> None:
    parser = argparse.ArgumentParser(prog="MirrorModel")
    parser.add_argument("-c", "--config_file")
    args = parser.parse_args()
    # Load Configuration
    config_string = pathlib.Path(args.config_file).read_text()
    config = Configuration.model_validate_json(config_string)
    print("--- 1. Renaming Original Model: ---")
    rename_model(config)

    print("--- 2. Mirroring Model: ---")
    mirrored_model = mirror_model(config)

    print("--- 3. Flipping Config [Right => Left]: ---")
    if mirrored_model:
        print(f"[INFO] Mirrored Model Name: {mirrored_model}")
        flip_config(config, mirrored_model)
        print("--- 4. Renaming Mirrored Model: ---")
        rename_model(config)


if __name__ == "__main__":
    main()
