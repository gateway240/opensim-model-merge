import argparse
import os
from pathlib import Path

from src.osim_splicer.mesh_mirror import convert_vtp_to_obj, mirror_vtp


def mirror_geometry(files: list[str], output_dir: str) -> None:
    for filename in files:
        # Make the mirrored version
        filepath = Path(filename)
        base_name = filepath.stem
        ext = filepath.suffix
        print(base_name)
        if base_name.startswith("r"):
            mirrored_name = f"l{base_name[1:]}.{ext}"
        else:
            mirrored_name = f"{base_name}_mirrored.{ext}"

        mirrored_output_path = os.path.join(output_dir, mirrored_name)
        mirror_vtp(filename, mirrored_output_path)


def rename_original_geometry(
    files: list[str], geometry_dir: str, output_dir: str, add_prefix: str
) -> list[str]:
    out_files = []
    for vtp_file in files:
        input_path = os.path.join(geometry_dir, vtp_file)
        output_path = os.path.join(
            output_dir, f"{add_prefix}{vtp_file}".replace(".vtp", ".obj")
        )
        out_files.append(output_path)
        # Saves original as .obj
        convert_vtp_to_obj(input_path, output_path)
    return out_files


def main() -> None:
    parser = argparse.ArgumentParser(prog="MirrorGeometry")
    parser.add_argument("--files", default="")
    parser.add_argument("--geometry_dir", default="models/das3/Geometry")
    parser.add_argument("--output_dir", default="output/Geometry")
    parser.add_argument("--add_prefix", default="")
    args = parser.parse_args()
    os.makedirs(args.output_dir, exist_ok=True)
    files = [item for item in args.files.split(",")]
    out_files = rename_original_geometry(
        files, args.geometry_dir, args.output_dir, args.add_prefix
    )
    mirror_geometry(out_files, args.output_dir)


if __name__ == "__main__":
    main()
