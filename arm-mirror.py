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

# Making the left arm from the right arm

T = TypeVar("T")


def find_by_name(items: List[T], name: str) -> Optional[T]:
    return next((item for item in items if getattr(item, "name", None) == name), None)


def extend_objects(dst: Objects, src: Objects):
    for field_info in fields(Objects):
        src_val = getattr(src, field_info.name)
        dst_val = getattr(dst, field_info.name)

        # Extend only if both are lists
        if isinstance(src_val, list) and isinstance(dst_val, list):
            dst_val.extend(src_val)


def rename_mesh(name: str) -> str:
    # Replace all occurrences of '_r_' with '_l_'
    name = name.replace("_r_", "_l_")

    # Replace 'r_' at the start with 'l_'
    if name.startswith("r_"):
        name = "l_" + name[2:]

    # Replace '_r' at the end with '_l'
    if name.endswith("_r"):
        name = name[:-2] + "_l"

    # Replace single 'r' at the start ONLY if the whole string is 'r' or followed by underscore
    if name.startswith("r") and (len(name) == 1 or name[1] == "_"):
        name = "l" + name[1:]

    # Replace single 'r' at the end ONLY if preceded by underscore or is the whole string
    if name.endswith("r") and (len(name) == 1 or name[-2] == "_"):
        name = name[:-1] + "l"

    return name


def rename_mesh_file(name: str) -> str:
    if name.startswith("r"):
        return "l" + name[1:]
    return name


def remove_negatives_from_string(s):
    """
    Takes a string of space-separated numbers and returns a string
    with all negative signs removed (i.e., absolute values).
    """
    try:
        # Split the string, convert to float, take absolute value
        numbers = [abs(float(num)) for num in s.split()]
        # Convert back to string with full precision
        return " ".join(repr(num) for num in numbers)
    except ValueError:
        raise ValueError(
            "Input string must contain only valid float numbers separated by spaces."
        )


def all_negatives_from_string(s):
    """
    Takes a string of space-separated numbers and returns a string
    with all negative signs added.
    """
    try:
        # Split the string, convert to float, take absolute value
        numbers = [-abs(float(num)) for num in s.split()]
        # Convert back to string with full precision
        return " ".join(repr(num) for num in numbers)
    except ValueError:
        raise ValueError(
            "Input string must contain only valid float numbers separated by spaces."
        )


def flip_signs_in_string(s):
    """
    Takes a string of space-separated numbers and returns a string
    with all signs flipped (positive becomes negative and vice versa).
    """
    try:
        numbers = [-float(num) for num in s.split()]
        return " ".join(repr(num) for num in numbers)
    except ValueError:
        raise ValueError(
            "Input string must contain only valid float numbers separated by spaces."
        )


def apply_signs(signs_str, numbers_str):
    """
    Apply a sequence of '+' or '-' signs to numbers in a string.

    Parameters:
      signs_str (str): Space-separated signs, e.g. '- - +'
      numbers_str (str): Space-separated numbers, e.g. '0.0014 -0.0152 0.0028'

    Returns:
      str: space-separated numbers with signs applied
    """
    signs = signs_str.split()
    numbers = numbers_str.split()

    if len(signs) != len(numbers):
        raise ValueError("Number of signs and numbers must be equal")

    result = []
    for sign, num_str in zip(signs, numbers):
        num = abs(float(num_str))
        if sign == "-":
            num = -num
        elif sign != "+":
            raise ValueError(f"Invalid sign: {sign}")
        result.append(repr(num))

    return " ".join(result)


def flip_order_and_signs(s):
    """
    Takes a space-separated string of numbers,
    reverses the order, and flips the sign of each number.
    """
    numbers = s.split()
    flipped = [-float(num) for num in reversed(numbers)]
    return " ".join(repr(num) for num in flipped)
def flip_first_number_sign(s):
    """
    Given a space-separated string of numbers, flips the sign of the first number only.
    
    Parameters:
        s (str): Input string, e.g. '0.0983 0.0167 0.0042'
    
    Returns:
        str: Modified string with the first number's sign flipped.
    """
    numbers = s.split()
    if not numbers:
        return s  # return original string if empty
    
    # Flip the sign of the first number
    first_flipped = -float(numbers[0])
    
    # Keep the rest as-is
    result = [repr(first_flipped)] + numbers[1:]
    
    return " ".join(result)


models_dir = "models"
output_dir = "output"
arm_model_name = "das3_v40600"
suffix = "left_mirror"
ext_osim = "osim"
arm_model = os.path.join(models_dir, f"{arm_model_name}.{ext_osim}")
# Parse XML

parser = XmlParser()
arm_model: OpenSimDocument = parser.parse(arm_model, OpenSimDocument)

# Modify
new_model_name = f"{arm_model_name}_{suffix}"
arm_model.model.name = new_model_name

# Clear Muscles and Forces
arm_model.model.force_set.objects = Objects()
arm_model.model.force_set.groups = Groups()
arm_model.model.probe_set.objects = Objects()
# Clear defaults block
arm_model.model.defaults = None

# Mirror existing arm

# Bodies
arm_body_set = arm_model.model.body_set.objects.body
for arm_body in arm_body_set:
    name = arm_body.name
    if name == "thorax":
        continue  # Skip 'thorax'
    if name.endswith("r"):
        new_name = rename_mesh(name)
    else:
        new_name = f"{name}_l"
    # arm_body.name = new_name
    # print(new_name)

    mesh_name = f"{name}_geom_1"
    frame_name = f"{name}_geom_frame_1"
    print(f"Starting: {mesh_name} and {frame_name}")
    if arm_body.attached_geometry:
        # print(arm_body.attached_geometry)
        found_mesh = find_by_name(arm_body.attached_geometry.mesh, mesh_name)
        if found_mesh:
            print(f"    Found mesh: {found_mesh.name}")
            new_mesh_name = rename_mesh(found_mesh.name)
            print(f"    - {new_mesh_name}")

            found_mesh.mesh_file = rename_mesh_file(found_mesh.mesh_file)
            print(found_mesh.mesh_file)
            if ".vtp" in found_mesh.mesh_file:
                found_mesh.mesh_file = found_mesh.mesh_file.replace(".vtp", ".obj")
            found_mesh.name = new_mesh_name
    # print('\nFinished with attached geometry!\n')
    if arm_body.components:
        found_frame = find_by_name(
            arm_body.components.physical_offset_frame, frame_name
        )
        if found_frame:
            print(f"    Found frame: {found_frame.name}")
            found_frame_name = found_frame.name
            new_found_frame = rename_mesh(found_frame_name)
            print(f"    - {new_found_frame}")
            if found_frame_name == "hand_r_geom_frame_1":
                found_frame.translation = apply_signs("+ + +", found_frame.translation)
                print("found hand")
            found_mesh = find_by_name(found_frame.attached_geometry.mesh, mesh_name)
            if found_mesh:
                print(f"    Found mesh: {found_mesh.name}")
                new_mesh_name = rename_mesh(found_mesh.name)
                print(f"    - {new_mesh_name}")

                found_mesh.mesh_file = rename_mesh_file(found_mesh.mesh_file)
                if ".vtp" in found_mesh.mesh_file:
                    found_mesh.mesh_file = found_mesh.mesh_file.replace(".vtp", ".obj")
                found_mesh.name = new_mesh_name


# Joints
arm_joint_set = arm_model.model.joint_set.objects
# Reset signs on SC joint
joint_name = "sc1"
coordinate_name = "SC_y"
frame_name = "thorax_offset"

found_joint: CustomJoint = find_by_name(
    arm_model.model.joint_set.objects.custom_joint, joint_name
)
if found_joint:
    print(f"Found joint: {found_joint.name}")
    found_coordinate: Coordinate = find_by_name(
        found_joint.coordinates.coordinate, coordinate_name
    )
    if found_coordinate:
        found_coordinate.default_value = -found_coordinate.default_value
        found_coordinate.range = flip_signs_in_string(found_coordinate.range)

    found_frame: PhysicalOffsetFrame = find_by_name(
        found_joint.frames.physical_offset_frame, frame_name
    )
    if found_frame:
        signs = "- - +"
        found_frame.translation = apply_signs(signs, found_frame.translation)
        print(found_frame.translation)
else:
    print(f"Joint '{joint_name}' not found.")

# Reset signs on AC_y joint
joint_name = "ac1"
coordinate_name = "AC_y"
frame_name = "clavicle_r_offset"

found_joint: CustomJoint = find_by_name(
    arm_model.model.joint_set.objects.custom_joint, joint_name
)
if found_joint:
    print(f"Found joint: {found_joint.name}")
    found_coordinate: Coordinate = find_by_name(
        found_joint.coordinates.coordinate, coordinate_name
    )
    if found_coordinate:
        print(found_coordinate)
        found_coordinate.default_value = -found_coordinate.default_value
        found_coordinate.range = flip_signs_in_string(found_coordinate.range)

    found_frame: PhysicalOffsetFrame = find_by_name(
        found_joint.frames.physical_offset_frame, frame_name
    )
    if found_frame:
        found_frame.translation = apply_signs("- - +", found_frame.translation)
        # print(found_frame.translation)
else:
    print(f"Joint '{joint_name}' not found.")

joint_coordinate_pairs = [
    ("sc2", "SC_z"),
    # ("sc3", "SC_x"),
    ("ac2", "AC_z"),
    # ("ac3", "AC_x"),
    # ("gh1", "GH_y"),
    ("gh2", "GH_z"),
    # ("gh3", "GH_yy"),
]

for joint_name, coordinate_name in joint_coordinate_pairs:
    found_joint: CustomJoint = find_by_name(
        arm_model.model.joint_set.objects.custom_joint, joint_name
    )
    if found_joint:
        print(f"Found joint: {found_joint.name}")
        found_coordinate: Coordinate = find_by_name(
            found_joint.coordinates.coordinate, coordinate_name
        )
        if found_coordinate:
            # print(found_coordinate)
            found_coordinate.range = flip_signs_in_string(found_coordinate.range)
            found_coordinate.default_value = -found_coordinate.default_value

joint_frame_pairs = [
    ("gh1", "scapula_r_offset"),
    ("rc", "radius_r_offset"),
    ("hu", "humerus_r_offset"),
    ("ur", "ulna_r_offset"),
]
for joint_name, frame_name in joint_frame_pairs:
    found_joint: CustomJoint = find_by_name(
        arm_model.model.joint_set.objects.custom_joint, joint_name
    )
    if found_joint:
        print(f"Found joint: {found_joint.name}")
        found_frame: PhysicalOffsetFrame = find_by_name(
            found_joint.frames.physical_offset_frame, frame_name
        )
        if found_frame:
            found_frame.translation = apply_signs("- - -", found_frame.translation)
            # print(found_coordinate)

# For weld joint - make code better
for joint_name, frame_name in joint_frame_pairs:
    found_joint = find_by_name(arm_model.model.joint_set.objects.weld_joint, joint_name)
    if found_joint:
        print(f"Found joint: {found_joint.name}")
        found_frame: PhysicalOffsetFrame = find_by_name(
            found_joint.frames.physical_offset_frame, frame_name
        )
        if found_frame:
            found_frame.translation = apply_signs("- - -", found_frame.translation)
            # print(found_coordinate)

# Fix the center of masses
com_bodies = [
    "clavicle_r",
    "scapula_r",
    "humerus_r",
    "ulna_r",
    "radius_r",
]

for body_name in com_bodies:
    found_body = find_by_name(
        arm_model.model.body_set.objects.body, body_name
    )
    if found_body:
        print(f"Fixing center of mass for: {found_body.name}")
        found_body.mass_center = flip_first_number_sign(found_body.mass_center)

# Serialize back
config = SerializerConfig(indent="  ")
serializer = XmlSerializer(context=parser.context, config=config)
new_xml = serializer.render(arm_model)

output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
path = Path(output_file)
with path.open("w") as fp:
    serializer.write(fp, arm_model)
print(f"arm mirror finished! wrote {output_file}")
