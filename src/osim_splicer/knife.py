from dataclasses import fields
from typing import List, Optional, TypeVar

from ..osim_schema import (
    Groups,
    Model,
    Objects,
)

T = TypeVar("T")


def extend_objects(dst: Objects, src: Objects) -> None:
    for field_info in fields(Objects):
        src_val = getattr(src, field_info.name)
        dst_val = getattr(dst, field_info.name)

        # Extend only if both are lists
        if isinstance(src_val, list) and isinstance(dst_val, list):
            dst_val.extend(src_val)


def find_by_name(items: List[T], name: str) -> Optional[T]:
    return next((item for item in items if getattr(item, "name", None) == name), None)


def remove_custom_joint_by_name(model: Model, joint_name: str) -> bool:
    joint_set = getattr(model, "joint_set", None)
    if not joint_set:
        print("No joint_set found.")
        return False

    joint_objects = getattr(joint_set, "objects", None)
    if not joint_objects or not hasattr(joint_objects, "custom_joint"):
        print("No joint_objects.custom_joint found.")
        return False

    found_joint = find_by_name(joint_objects.custom_joint, joint_name)
    if found_joint:
        joint_objects.custom_joint.remove(found_joint)
        print(f"Removed old joint: {found_joint.name}")
        return True
    else:
        print(f"Joint '{joint_name}' not found.")
        return False


def remove_body_by_name(model: Model, body_name: str) -> bool:
    body_set = getattr(model, "body_set", None)
    if not body_set:
        print("No body_set found.")
        return False

    body_objects = getattr(body_set, "objects", None)
    if not body_objects or not hasattr(body_objects, "body"):
        print("No body_objects.body found.")
        return False

    found_body = find_by_name(body_objects.body, body_name)
    if found_body:
        body_objects.body.remove(found_body)
        print(f"Removed old joint: {found_body.name}")
        return True
    else:
        print(f"Body '{body_name}' not found.")
        return False


def rotate_joint_frame_orientation(
    model: Model, joint_name: str, frame_name: str, orientation_str: str
) -> bool:
    joint_set = getattr(model, "joint_set", None)
    if not joint_set:
        print("No joint_set found.")
        return False

    joint_objects = getattr(joint_set, "objects", None)
    if not joint_objects or not hasattr(joint_objects, "custom_joint"):
        print("No custom_joint list found in joint_objects.")
        return False

    found_joint = find_by_name(joint_objects.custom_joint, joint_name)
    if not found_joint:
        print(f"Joint '{joint_name}' not found.")
        return False

    print(f"Found joint: {found_joint.name}")

    frames = getattr(found_joint, "frames", None)
    if not frames or not hasattr(frames, "physical_offset_frame"):
        print(f"Joint '{joint_name}' does not have physical_offset_frame(s).")
        return False

    found_frame = find_by_name(frames.physical_offset_frame, frame_name)
    if not found_frame:
        print(f"Frame '{frame_name}' not found in joint '{joint_name}'.")
        return False

    print(f"Found frame: {found_frame.name}")
    found_frame.orientation = orientation_str
    print(f"Set orientation of frame '{frame_name}' to '{orientation_str}'")
    return True


def delete_force_set(model: Model) -> None:
    force_set = getattr(model, "force_set", None)
    if not force_set:
        print("No force_set found on model.")
        return

    if hasattr(force_set, "objects"):
        force_set.objects = Objects()
    else:
        print("force_set has no 'objects' attribute.")

    if hasattr(force_set, "groups"):
        force_set.groups = Groups()
    else:
        print("force_set has no 'groups' attribute.")

    print("Force set cleared.")
