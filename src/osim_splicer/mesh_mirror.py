import pyvista as pv


def convert_vtp_to_obj(input_path: str, output_path: str) -> None:
    """Reads a VTP mesh and saves it as OBJ."""
    mesh = pv.read(input_path)
    mesh.save(output_path)
    print(f"Saved OBJ: {output_path}")


def mirror_vtp(input_path: str, output_path: str) -> None:
    """Converts VTP to OBJ, then creates and saves mirrored OBJ."""

    # Load the VTP mesh
    mesh = pv.read(input_path)

    # Mirror mesh about the X axis through the origin
    mirrored_mesh = mesh.reflect((1, 0, 0), point=(0, 0, 0))

    # Flip normals for correct rendering
    mirrored_mesh.flip_faces(inplace=True)

    # Save mirrored mesh as OBJ to mirrored_output_path
    mirrored_mesh.save(output_path)

    print(f"Saved mirrored OBJ: {output_path}")
