import argparse
import os
import pathlib

from src.osim_splicer.configuration import Configuration
from src.osim_splicer.io import read_opensim_doc, write_opensim_doc_full
from src.osim_splicer.rename import (
    bulk_rename_joints_and_coordinates,
    rename_body_and_references,
)


def rename_original_model(config: Configuration) -> None:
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
            rename_body_and_references(
                osim_model, rename_body.source, rename_body.dest, geo_config
            )

        for rename_joint in osim_config.joints:
            bulk_rename_joints_and_coordinates(
                osim_model,
                rename_joint.source,
                rename_joint.dest,
                rename_joint.coordinates,
            )

        # Serialize back
        output_file = os.path.join(osim_config.output_dir, osim_config.model.dest)
        print(output_file)
        write_opensim_doc_full(osim_doc, output_file, input_path)


def main() -> None:
    parser = argparse.ArgumentParser(prog="MirrorModel")
    parser.add_argument("-c", "--config_file")
    args = parser.parse_args()
    # Load Configuration
    config_string = pathlib.Path(args.config_file).read_text()
    config = Configuration.model_validate_json(config_string)
    print(f"Loaded Config: {config}")
    rename_original_model(config)


if __name__ == "__main__":
    main()
