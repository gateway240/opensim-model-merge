from typing import List, Union

from ..osim_schema import CustomJoint, Model, ScapulothoracicJoint, WeldJoint
from .configuration import GeometryConfiguration, RenameSimple


def rename_body_and_references(
    model: Model,
    old_body_name: str,
    new_body_name: str,
    geo_config: GeometryConfiguration,
) -> None:
    """
    Renames a Body and all related references in PhysicalOffsetFrames and JointSet.

    Parameters:
        model: The full model object
        old_body_name (str): Original name of the body (e.g. "hand_r")
        new_body_name (str): New name of the body (e.g. "hand_l")
    """

    # STEP 1: Find and rename the body
    if (body_set := model.body_set) is None:
        return
    if (objects := body_set.objects) is None:
        return
    body_list = objects.body
    body = next((b for b in body_list if b.name == old_body_name), None)

    if not body:
        print(f"[WARN] Body '{old_body_name}' not found.")
        return

    print(f"[INFO] Renaming body: {old_body_name} → {new_body_name}")
    body.name = new_body_name

    # STEP 2: Rename PhysicalOffsetFrames inside components
    if body.components and hasattr(body.components, "physical_offset_frame"):
        pofs = body.components.physical_offset_frame
        for pof in pofs:
            if pof.name is not None and old_body_name in pof.name:
                old_name = pof.name
                pof.name = old_name.replace(old_body_name, new_body_name, 1)
                print(f"[INFO] Renamed PhysicalOffsetFrame: {old_name} → {pof.name}")
            # Rename socket_parent if it points to the old body
            if pof.socket_parent and f"/bodyset/{old_body_name}" in pof.socket_parent:
                old_socket = pof.socket_parent
                pof.socket_parent = old_socket.replace(
                    f"/bodyset/{old_body_name}", f"/bodyset/{new_body_name}", 1
                )
                print(
                    f"[INFO] Updated socket_parent: {old_socket} → {pof.socket_parent}"
                )
    # Rename
    if body.components and hasattr(body.components, "physical_offset_frame"):
        pofs = body.components.physical_offset_frame
    # STEP 3: Update joint references (parent_frame, child_frame)
    joint_types = [
        "custom_joint",
        "weld_joint",
        "ball_joint",
        "scapulothoracic_joint",
        # Add more joint types if needed
    ]

    for joint_type in joint_types:
        if (joint_set := model.joint_set) is None:
            return
        joints = getattr(joint_set.objects, joint_type, [])
        for joint in joints:
            # print(joint.socket_parent_frame)
            # Rename socket_parent_frame
            if hasattr(joint, "socket_parent_frame") and joint.socket_parent_frame:
                if f"{old_body_name}" in joint.socket_parent_frame:
                    old_val = joint.socket_parent_frame
                    joint.socket_parent_frame = old_val.replace(
                        f"{old_body_name}", f"{new_body_name}", 1
                    )
                    print(
                        f"[INFO] Updated socket_parent_frame: {old_val} → {joint.socket_parent_frame}"
                    )

            # Rename socket_child_frame
            if hasattr(joint, "socket_child_frame") and joint.socket_child_frame:
                if f"{old_body_name}" in joint.socket_child_frame:
                    old_val = joint.socket_child_frame
                    joint.socket_child_frame = old_val.replace(
                        f"{old_body_name}", f"{new_body_name}", 1
                    )
                    print(
                        f"[INFO] Updated socket_child_frame: {old_val} → {joint.socket_child_frame}"
                    )

            # --- STEP 4: Rename PhysicalOffsetFrames inside Joint.frames ---
            if joint.frames and hasattr(joint.frames, "physical_offset_frame"):
                j_pofs = joint.frames.physical_offset_frame
                for pof in j_pofs:
                    # Rename the frame name
                    if pof.name and old_body_name in pof.name:
                        old_name = pof.name
                        pof.name = old_name.replace(old_body_name, new_body_name, 1)
                        print(f"[INFO] Renamed POF (in joint): {old_name} → {pof.name}")

                    # Rename socket_parent
                    if pof.socket_parent and f"{old_body_name}" in pof.socket_parent:
                        old_socket = pof.socket_parent
                        pof.socket_parent = old_socket.replace(
                            f"{old_body_name}", f"{new_body_name}", 1
                        )
                        print(
                            f"[INFO] Updated socket_parent (in joint): {old_socket} → {pof.socket_parent}"
                        )


def bulk_rename_joints_and_coordinates(
    model: Model,
    old_joint_name: str,
    new_joint_name: str,
    coordinates: list[RenameSimple],
) -> None:
    """
    Rename a single joint and coordinate pair.

    Args:
        model: The model containing joint_set with CustomJoint list.
        old_joint_name: Original joint name.
        new_joint_name: New joint name.
        coordinates: to rename
    """
    if (joint_set := model.joint_set) is None:
        return
    if (objects := joint_set.objects) is None:
        return
    joint_list: List[Union[CustomJoint, WeldJoint, ScapulothoracicJoint]] = (
        objects.custom_joint + objects.weld_joint + objects.scapulothoracic_joint
    )

    for joint in joint_list:
        if joint.name == old_joint_name:
            print(f"[INFO] Renaming joint: {old_joint_name} → {new_joint_name}")
            joint.name = new_joint_name

            if hasattr(joint, "coordinates") and joint.coordinates:
                for coord in joint.coordinates.coordinate:
                    first_or_default = next(
                        (x for x in coordinates if x.source == coord.name), None
                    )
                    if first_or_default:
                        print(
                            f"  [INFO] Renaming coordinate: {first_or_default.source} => {first_or_default.dest}"
                        )
                        coord.name = first_or_default.dest
            # Rename TransformAxis coordinates references
            if (
                hasattr(joint, "spatial_transform")
                and joint.spatial_transform
                and joint.spatial_transform.transform_axis
            ):
                for axis in joint.spatial_transform.transform_axis:
                    # Check if this TransformAxis has a coordinate reference
                    first_or_default = next(
                        (x for x in coordinates if x.source == axis.coordinates), None
                    )
                    if hasattr(axis, "coordinates") and first_or_default:
                        print(
                            f"  [INFO] Renaming TransformAxis coordinate reference: {first_or_default.source} => {first_or_default.dest}"
                        )
                        axis.coordinates = first_or_default.dest
            return  # Stop after first match

    print(f"[WARN] Joint '{old_joint_name}' not found.")
