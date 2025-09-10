import os
import pyvista as pv

geometry_dir = 'models/das3/Geometry'


# List of right-side VTP filenames to process
vtp_files = [
    'rscapula.vtp',
    'rclavicle.vtp',
    'r_hand.vtp',
    'rhumerus.vtp',
    'rradius.vtp',
    'rulna.vtp'
]
# Loop through each VTP file
for vtp_file in vtp_files:
    input_path = os.path.join(geometry_dir, vtp_file)

    # Load the VTP mesh
    mesh = pv.read(input_path)

    # Mirror the mesh across the X-axis (YZ plane)
    mirrored_mesh = mesh.reflect((1, 0, 0), point=(0, 0, 0))

    # Flip normals for rendering correctness
    mirrored_mesh.flip_faces(inplace=True)

    # Create new filename: replace "r" with "l" and change extension to .obj
    base_name = os.path.splitext(vtp_file)[0]
    if base_name.startswith('r'):
        mirrored_name = 'l' + base_name[1:]
    else:
        mirrored_name = base_name + '_mirrored'

    output_file = mirrored_name + '.obj'
    output_path = os.path.join(geometry_dir, output_file)

    # Save the mirrored mesh as OBJ
    mirrored_mesh.save(output_path)

    print(f"Saved mirrored OBJ: {output_file}")
