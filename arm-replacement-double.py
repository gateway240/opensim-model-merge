import os
from pathlib import Path
from dataclasses import fields
from typing import List, TypeVar, Optional

from osim_schema import (
    OpenSimDocument,
    Body,
    CustomJoint,
    PhysicalOffsetFrame,
    Objects,
    Groups,
)
from xsdata.formats.dataclass.parsers import XmlParser
from xsdata.formats.dataclass.serializers import XmlSerializer
from xsdata.formats.dataclass.serializers.config import SerializerConfig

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


models_dir = "models"
output_dir = "output"
base_model_name = "gait2392_thelen2003muscle"
# Assumed to include thorax
arm_model_name = "das3_v40600_right_rename"
left_arm_model_name = "das3_v40600_left_mirror_rename"

suffix = "das_arm_both"
ext_osim = "osim"
base_model = os.path.join(models_dir, f"{base_model_name}.{ext_osim}")
arm_model = os.path.join(models_dir, f"{arm_model_name}.{ext_osim}")
arm_model_left = os.path.join(models_dir, f"{left_arm_model_name}.{ext_osim}")
# Parse XML

parser = XmlParser()
opensim_model: OpenSimDocument = parser.parse(base_model, OpenSimDocument)
arm_model: OpenSimDocument = parser.parse(arm_model, OpenSimDocument)
arm_model_left: OpenSimDocument = parser.parse(arm_model_left, OpenSimDocument)

# Modify
new_model_name = f"{base_model_name}_{suffix}"
opensim_model.model.name = new_model_name

# Clear Muscles and Forces
opensim_model.model.force_set.objects = Objects()
opensim_model.model.force_set.groups = Groups()
opensim_model.model.probe_set.objects = Objects()
# Clear defaults block
opensim_model.model.defaults = None

# Remove left arm thorax
torso_name = "thorax"
found_torso: Body = find_by_name(arm_model_left.model.body_set.objects.body, torso_name)
if found_torso:
    print(f"Found torso: {found_torso.name}")
    arm_model_left.model.body_set.objects.body.remove(found_torso)
    print(f"Removed old {found_torso.name}!")
# Remove old torso - gait2392 has no arms!
# This is used below! Be careful
torso_name = "torso"
found_torso: Body = find_by_name(opensim_model.model.body_set.objects.body, torso_name)
if found_torso:
    print(f"Found torso: {found_torso.name}")
    opensim_model.model.body_set.objects.body.remove(found_torso)
    print(f"Removed old torso!")


# found_joint: CustomJoint = find_by_name(
#     opensim_model.model.joint_set.objects.custom_joint, joint_name
# )

# if found_joint:
#     print(f"Found joint: {found_joint.name}")
#     opensim_model.model.joint_set.objects.custom_joint.remove(found_joint)
#     print(f"Removed old arm joint!")
# else:
#     print(f"Joint '{joint_name}' not found.")


# Insert new arm

# Bodies
arm_body_set = arm_model.model.body_set.objects.body
arm_body_set_left = arm_model_left.model.body_set.objects.body
opensim_model.model.body_set.objects.body.extend(arm_body_set)
opensim_model.model.body_set.objects.body.extend(arm_body_set_left)

# Splice the new torso on properly
# Rename thorax to torso
thorax_name = "thorax"
found_thorax: Body = find_by_name(arm_body_set, thorax_name)
if found_thorax:
    print(f"Found thorax: {found_thorax.name}")
    found_thorax.name = torso_name
    print(f"Renamed thorax to torso!")


# Remove old base joint
joint_name = "base"
found_joint = find_by_name(arm_model.model.joint_set.objects.weld_joint, joint_name)

if found_joint:
    print(f"Found joint: {found_joint.name}")
    arm_model.model.joint_set.objects.weld_joint.remove(found_joint)
    print(f"Removed old {found_joint.name} joint!")
else:
    print(f"Joint '{joint_name}' not found.")

# Splice the new torso on properly

# Remove old base joint
joint_name = "base"
found_joint = find_by_name(
    arm_model_left.model.joint_set.objects.weld_joint, joint_name
)

if found_joint:
    print(f"Found joint: {found_joint.name}")
    arm_model_left.model.joint_set.objects.weld_joint.remove(found_joint)
    print(f"Removed old {found_joint.name} joint!")
else:
    print(f"Joint '{joint_name}' not found.")


# Update torso connections for sc1
joint_name = "sc1_r"
frame_name = "thorax_offset"

found_joint: CustomJoint = find_by_name(
    arm_model.model.joint_set.objects.custom_joint, joint_name
)

if found_joint:
    print(f"Found joint: {found_joint.name}")
    found_frame: PhysicalOffsetFrame = find_by_name(
        found_joint.frames.physical_offset_frame, frame_name
    )
    if found_frame:
        print(f"Found frame: {found_frame.name}")
        found_frame.socket_parent = "/bodyset/torso"
else:
    print(f"Joint '{joint_name}' not found.")

joint_name = "sc1_l"
frame_name = "thorax_offset"

found_joint: CustomJoint = find_by_name(
    arm_model_left.model.joint_set.objects.custom_joint, joint_name
)

if found_joint:
    print(f"Found joint: {found_joint.name}")
    found_frame: PhysicalOffsetFrame = find_by_name(
        found_joint.frames.physical_offset_frame, frame_name
    )
    if found_frame:
        print(f"Found frame: {found_frame.name}")
        found_frame.socket_parent = "/bodyset/torso"
else:
    print(f"Joint '{joint_name}' not found.")
# Joints
arm_joint_set = arm_model.model.joint_set.objects
arm_joint_set_left = arm_model_left.model.joint_set.objects
extend_objects(opensim_model.model.joint_set.objects, arm_joint_set)
extend_objects(opensim_model.model.joint_set.objects, arm_joint_set_left)

# Fix torso positioning for new torso
joint_name = "back"
frame_name = "torso_offset"

found_joint: CustomJoint = find_by_name(
    opensim_model.model.joint_set.objects.custom_joint, joint_name
)

if found_joint:
    print(f"Found joint: {found_joint.name}")
    found_frame: PhysicalOffsetFrame = find_by_name(
        found_joint.frames.physical_offset_frame, frame_name
    )
    if found_frame:
        print(f"Found frame: {found_frame.name}")
        found_frame.translation = "0 -0.4 0"
        found_frame.orientation = "0 1.5707962512969971 0"
else:
    print(f"Joint '{joint_name}' not found.")


# Serialize back
config = SerializerConfig(indent="  ")
serializer = XmlSerializer(context=parser.context, config=config)
new_xml = serializer.render(opensim_model)

output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
path = Path(output_file)
with path.open("w") as fp:
    serializer.write(fp, opensim_model)
print("arm replacement finished!")
