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
knee_model_name = "Lerner_knee_left"
suffix = "Lerner_knee_left"
ext_osim = "osim"
base_model = os.path.join(models_dir, f"{base_model_name}.{ext_osim}")
knee_model = os.path.join(models_dir, f"{knee_model_name}.{ext_osim}")
# Parse XML

parser = XmlParser()
opensim_model: OpenSimDocument = parser.parse(base_model, OpenSimDocument)
knee_model: OpenSimDocument = parser.parse(knee_model, OpenSimDocument)

# Modify
new_model_name = f"{base_model_name}_{suffix}"
opensim_model.model.name = new_model_name
# Clear Muscles and Forces
opensim_model.model.force_set.objects = Objects()
opensim_model.model.force_set.groups = Groups()

# Remove old knee
joint_name = "knee_l"

found_joint: CustomJoint = find_by_name(
    opensim_model.model.joint_set.objects.custom_joint, joint_name
)

if found_joint:
    print(f"Found joint: {found_joint.name}")
    opensim_model.model.joint_set.objects.custom_joint.remove(found_joint)
    print(f"Removed old knee joint!")
else:
    print(f"Joint '{joint_name}' not found.")


# Insert new knee

# Bodies
knee_body_set = knee_model.model.body_set.objects.body
opensim_model.model.body_set.objects.body.extend(knee_body_set)

# Joints
knee_joint_set = knee_model.model.joint_set.objects
extend_objects(opensim_model.model.joint_set.objects, knee_joint_set)

# Constraint Sets
knee_constraint_set = knee_model.model.constraint_set.objects
extend_objects(opensim_model.model.constraint_set.objects, knee_constraint_set)

# Serialize back
config = SerializerConfig(indent="  ")
serializer = XmlSerializer(context=parser.context, config=config)
new_xml = serializer.render(opensim_model)

output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
path = Path(output_file)
with path.open("w") as fp:
    serializer.write(fp, opensim_model)
print("Knee replacement finished!")
