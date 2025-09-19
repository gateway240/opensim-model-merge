import os
import pyvista as pv
import numpy as np

geometry_dir = "models/das3/Geometry"
output_dir = "output/Geometry"

# List of right-side VTP filenames to process
vtp_files = [
    "rscapula.vtp",
    "rclavicle.vtp",
    "r_hand.vtp",
    "rhumerus.vtp",
    "rradius.vtp",
    "rulna.vtp",
]
# Loop through each VTP file
for vtp_file in vtp_files:
    input_path = os.path.join(geometry_dir, vtp_file)

    # Load the VTP mesh
    mesh = pv.read(input_path)
    mesh.save(os.path.join(output_dir, vtp_file.replace(".vtp", ".obj")))

    # Mirror the mesh across the X-axis (YZ plane)
    # if vtp_file == 'rclavicle.vtp':
    #     center = mesh.center
    #     print(center)
    #     # Step 1: Find the leftmost point (minimum X)
    #     points = mesh.points
    #     min_x_index = np.argmin(points[:, 0])        # Index of point with smallest X
    #     leftmost_point = points[min_x_index]         # Coordinates of that point
    #     print(f"Leftmost point: {leftmost_point}")
    #     # Find index of point with minimum Y (lowest point)
    #     min_y_index = np.argmin(points[:, 1])  # 1 is Y-coordinate

    #     # Get the coordinates of the lowest point
    #     lowest_point = points[min_y_index]

    #     min_z_index = np.argmin(points[:, 2])
    #     lowest_point_z = points[min_z_index]
    #     print(f"Lowest point (min Z): {lowest_point_z}")

    #     print(f"Lowest point (min Y): {lowest_point}")
    #     mirrored_mesh = mesh.reflect((1,0,0), point=leftmost_point)
    #     # mirrored_mesh = mirrored_mesh.reflect((0, 0, 1), point=(0, 0, 0))
    # else:
    mirrored_mesh = mesh.reflect((1, 0, 0), point=(0, 0, 0))

    # Flip normals for rendering correctness
    mirrored_mesh.flip_faces(inplace=True)

    # Create new filename: replace "r" with "l" and change extension to .obj
    base_name = os.path.splitext(vtp_file)[0]
    if base_name.startswith("r"):
        mirrored_name = "l" + base_name[1:]
    else:
        mirrored_name = base_name + "_mirrored"

    output_file = mirrored_name + ".obj"
    output_path = os.path.join(output_dir, output_file)

    # Save the mirrored mesh as OBJ
    mirrored_mesh.save(output_path)

    print(f"Saved mirrored OBJ: {output_file}")
