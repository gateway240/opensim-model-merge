import os
from pathlib import Path
from dataclasses import fields
from typing import List, TypeVar, Optional

from osim_schema import (
    OpenSimDocument,
    Body,
    Coordinate,
    CustomJoint,
    PhysicalOffsetFrame,
    Objects,
    Groups,
)
from xsdata.formats.dataclass.parsers import XmlParser
from xsdata.formats.dataclass.serializers import XmlSerializer
from xsdata.formats.dataclass.serializers.config import SerializerConfig


def rename_body_and_references(model, old_body_name: str, new_body_name: str):
    """
    Renames a Body and all related references in PhysicalOffsetFrames and JointSet.

    Parameters:
        model: The full model object
        old_body_name (str): Original name of the body (e.g. "hand_r")
        new_body_name (str): New name of the body (e.g. "hand_l")
    """

    # STEP 1: Find and rename the body
    body_list = model.body_set.objects.body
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
            if hasattr(pof, "name") and old_body_name in pof.name:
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

    # STEP 3: Update joint references (parent_frame, child_frame)
    joint_types = [
        "custom_joint",
        "weld_joint",
        "ball_joint",
        # Add more joint types if needed
    ]

    old_frame_prefix = f"{old_body_name}_geom_frame"
    new_frame_prefix = f"{new_body_name}_geom_frame"

    for joint_type in joint_types:
        joints = getattr(model.joint_set.objects, joint_type, [])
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
    model, old_joint_name, new_joint_name, old_coord_name, new_coord_name
):
    """
    Rename a single joint and coordinate pair.

    Args:
        model: The model containing joint_set with CustomJoint list.
        old_joint_name: Original joint name.
        new_joint_name: New joint name.
        old_coord_name: Original coordinate name.
        new_coord_name: New coordinate name.
    """
    joint_lists = [
        model.joint_set.objects.custom_joint,
        model.joint_set.objects.weld_joint,
    ]

    for joint_list in joint_lists:
        for joint in joint_list:
            if joint.name == old_joint_name:
                print(f"[INFO] Renaming joint: {old_joint_name} → {new_joint_name}")
                joint.name = new_joint_name

                if hasattr(joint, "coordinates") and joint.coordinates:
                    for coord in joint.coordinates.coordinate:
                        if coord.name == old_coord_name:
                            print(
                                f"  [INFO] Renaming coordinate: {old_coord_name} → {new_coord_name}"
                            )
                            coord.name = new_coord_name
                # Rename TransformAxis coordinates references
                if (
                    hasattr(joint, "spatial_transform")
                    and joint.spatial_transform
                    and joint.spatial_transform.transform_axis
                ):
                    for axis in joint.spatial_transform.transform_axis:
                        # Check if this TransformAxis has a coordinate reference
                        if (
                            hasattr(axis, "coordinates")
                            and axis.coordinates == old_coord_name
                        ):
                            print(
                                f"  [INFO] Renaming TransformAxis coordinate reference: {old_coord_name} → {new_coord_name}"
                            )
                            axis.coordinates = new_coord_name
                return  # Stop after first match

    print(f"[WARN] Joint '{old_joint_name}' not found.")


models_dir = "models"
output_dir = "output"
arm_model_name = "das3_v40600_left_mirror"
suffix = "rename"
ext_osim = "osim"
arm_model = os.path.join(models_dir, f"{arm_model_name}.{ext_osim}")
# Parse XML

parser = XmlParser()
arm_model: OpenSimDocument = parser.parse(arm_model, OpenSimDocument)

# Modify
new_model_name = f"{arm_model_name}_{suffix}"
arm_model.model.name = new_model_name

# Clear defaults block
arm_model.model.defaults = None

# Mirror existing arm
rename_body_pairs = [
    ("clavicle_1", "clavicle_1_l"),
    ("clavicle_2", "clavicle_2_l"),
    ("clavicle_r", "clavicle_l"),
    ("scapula_1", "scapula_1_l"),
    ("scapula_2", "scapula_2_l"),
    ("scapula_r", "scapula_l"),
    ("humerus_r", "humerus_l"),
    ("humerus_1", "humerus_1_l"),
    ("humerus_2", "humerus_2_l"),
    ("radius_r", "radius_l"),
    ("ulna_r", "ulna_l"),
    ("hand_r", "hand_l"),
    # Add more
]

rename_joint_pairs = [
    ("sc1", "sc1_l", "SC_y", "SC_l_y"),
    ("sc2", "sc2_l", "SC_z", "SC_l_z"),
    ("sc3", "sc3_l", "SC_x", "SC_l_x"),
    ("rc", "rc_l", "", ""),
    ("ac1", "ac1_l", "AC_y", "AC_l_y"),
    ("ac2", "ac2_l", "AC_z", "AC_l_z"),
    ("ac3", "ac3_l", "AC_x", "AC_l_x"),
    ("gh1", "gh1_l", "GH_y", "GH_l_y"),
    ("gh2", "gh2_l", "GH_z", "GH_l_z"),
    ("gh3", "gh3_l", "GH_yy", "GH_l_yy"),
    ("hu", "hu_l", "EL_x", "EL_l_x"),
    ("ur", "ur_l", "PS_y", "PS_l_y"),
]

for old_name, new_name in rename_body_pairs:
    rename_body_and_references(arm_model.model, old_name, new_name)


for (
    old_joint_name,
    new_joint_name,
    old_coord_name,
    new_coord_name,
) in rename_joint_pairs:
    bulk_rename_joints_and_coordinates(
        arm_model.model,
        old_joint_name,
        new_joint_name,
        old_coord_name,
        new_coord_name,
    )


# Serialize back
config = SerializerConfig(indent="  ")
serializer = XmlSerializer(context=parser.context, config=config)
new_xml = serializer.render(arm_model)

output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
path = Path(output_file)
with path.open("w") as fp:
    serializer.write(fp, arm_model)
print(f"arm rename finished! wrote {output_file}")
