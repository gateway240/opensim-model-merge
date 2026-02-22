import argparse
import os
import pathlib

from src.osim_splicer.configuration import Configuration
from src.osim_splicer.io import read_opensim_doc, write_opensim_doc_full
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
    new_model_name = pathlib.Path(osim_config.model.dest).stem
    if (osim_model := osim_doc.model) is not None:
        osim_model.name = new_model_name

        # Clear defaults block
        osim_model.defaults = None

        for rename_body in osim_config.bodies:
            rename_body_and_references(osim_model, rename_body, geo_config)

        for rename_joint in osim_config.joints:
            rename_joint_and_coordinates(osim_model, rename_joint)

        # Serialize back
        output_file = os.path.join(osim_config.output_dir, osim_config.model.dest)
        print(f"Writing updated model to: {output_file}")
        write_opensim_doc_full(osim_doc, output_file, input_path)
        return output_file


def flip_sides(dest: str) -> str:
    result = dest
    if "_r" in dest:
        result = dest.replace("_r", "_l")
    if "r_" in dest:
        result = dest.replace("r_", "l_")
    print(f"[INFO] Flipping {dest} => {result}")
    return result


def flip_config(config: Configuration, new_model: str) -> None:
    osim_config = config.osim_model_config
    geo_config = config.geometry_config
    osim_config.model.dest = new_model
    # Geometry
    for file in geo_config.files:
        file.dest = flip_sides(file.dest)

    # Bodies
    for body in osim_config.bodies:
        body.dest = flip_sides(body.dest)

    # Joints
    for joint in osim_config.joints:
        joint.dest = flip_sides(joint.dest)
        for coord in joint.coordinates:
            coord.dest = flip_sides(coord.dest)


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
    mirrored_model = "ScapulothorachicJoint_Shoulder_v40600_mirrored.osim"

    print("--- 3. Flipping Config [Right => Left]: ---")
    flip_config(config, mirrored_model)

    print("--- 4. Renaming Mirrored Model: ---")
    rename_model(config)


if __name__ == "__main__":
    main()
