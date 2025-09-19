import os

from .src.osim_splicer.mesh_mirror import convert_vtp_to_obj, mirror_vtp

geometry_dir = "models/das3/Geometry"
output_dir = "output/Geometry"

vtp_files = [
    "rscapula.vtp",
    "rclavicle.vtp",
    "r_hand.vtp",
    "rhumerus.vtp",
    "rradius.vtp",
    "rulna.vtp",
]

for vtp_file in vtp_files:
    input_path = os.path.join(geometry_dir, vtp_file)
    output_path = os.path.join(output_dir, vtp_file.replace(".vtp", ".obj"))

    # Saves original as .obj
    convert_vtp_to_obj(input_path, output_path)

    # Make the mirrored version
    base_name = os.path.splitext(vtp_file)[0]
    if base_name.startswith("r"):
        mirrored_name = "l" + base_name[1:] + ".obj"
    else:
        mirrored_name = base_name + "_mirrored.obj"

    mirrored_output_path = os.path.join(output_dir, mirrored_name)
    mirror_vtp(input_path, mirrored_output_path)
