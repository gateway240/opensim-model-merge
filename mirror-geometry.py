import argparse
import os
import pathlib

from src.osim_splicer.configuration import Configuration, RenameSimple
from src.osim_splicer.mesh_mirror import convert_vtp_to_obj, mirror_vtp


def mirror_geometry(files: list[RenameSimple], output_dir: str) -> None:
    for file in files:
        # Make the mirrored version
        input_path = os.path.join(output_dir, file.dest)
        filepath = pathlib.Path(input_path)
        base_name = filepath.stem
        ext = filepath.suffix
        if base_name.startswith("r"):
            mirrored_name = f"l{base_name[1:]}{ext}"
        else:
            mirrored_name = f"{base_name}_mirrored{ext}"

        mirrored_output_path = os.path.join(output_dir, mirrored_name)
        mirror_vtp(input_path, mirrored_output_path)


def rename_original_geometry(
    files: list[RenameSimple], geometry_dir: str, output_dir: str
) -> None:
    for file in files:
        input_path = os.path.join(geometry_dir, file.source)
        output_path = os.path.join(output_dir, file.dest)
        # Saves original as .obj
        convert_vtp_to_obj(input_path, output_path)


def main() -> None:
    parser = argparse.ArgumentParser(prog="MirrorGeometry")
    parser.add_argument("-c", "--config_file")
    args = parser.parse_args()
    # Load Configuration
    config_string = pathlib.Path(args.config_file).read_text()
    config = Configuration.model_validate_json(config_string)
    print(f"Loaded Config: {config}")
    geo_conf = config.geometry_config
    os.makedirs(geo_conf.output_dir, exist_ok=True)
    # Rename and mirror
    rename_original_geometry(geo_conf.files, geo_conf.input_dir, geo_conf.output_dir)
    mirror_geometry(geo_conf.files, geo_conf.output_dir)


if __name__ == "__main__":
    main()
