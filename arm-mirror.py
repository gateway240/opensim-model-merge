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
    name = name.replace('_r_', '_l_')

    # Replace 'r_' at the start with 'l_'
    if name.startswith('r_'):
        name = 'l_' + name[2:]

    # Replace '_r' at the end with '_l'
    if name.endswith('_r'):
        name = name[:-2] + '_l'

    # Replace single 'r' at the start ONLY if the whole string is 'r' or followed by underscore
    if name.startswith('r') and (len(name) == 1 or name[1] == '_'):
        name = 'l' + name[1:]

    # Replace single 'r' at the end ONLY if preceded by underscore or is the whole string
    if name.endswith('r') and (len(name) == 1 or name[-2] == '_'):
        name = name[:-1] + 'l'

    return name

def rename_mesh_file(name: str) -> str:
    if name.startswith('r'):
        return 'l' + name[1:]
    return name
    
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

# Clear defaults block
arm_model.model.defaults = None

# Mirror existing arm

# Bodies
arm_body_set = arm_model.model.body_set.objects.body
for arm_body in arm_body_set:
    name = arm_body.name
    if name == "thorax":
        continue  # Skip 'thorax'
    if 'r' in name:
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
        found_mesh = find_by_name(arm_body.attached_geometry.mesh, mesh_name )
        if found_mesh:
            print(f"    Found mesh: {found_mesh.name}")
            new_mesh_name = rename_mesh(found_mesh.name)
            print(f"    - {new_mesh_name}")

            found_mesh.mesh_file = rename_mesh_file(found_mesh.mesh_file)
            print(found_mesh.mesh_file)
            if ".vtp" in found_mesh.mesh_file:
                found_mesh.mesh_file = found_mesh.mesh_file.replace('.vtp','.obj')
            found_mesh.name = new_mesh_name
    # print('\nFinished with attached geometry!\n')
    if arm_body.components:
        found_frame = find_by_name(arm_body.components.physical_offset_frame, frame_name )
        if found_frame:
            print(f"    Found frame: {found_frame.name}")
            found_frame_name = found_frame.name
            new_found_frame= rename_mesh(found_frame_name)
            print(f"    - {new_found_frame}")
            found_mesh = find_by_name(found_frame.attached_geometry.mesh, mesh_name )
            if found_mesh:
                print(f"    Found mesh: {found_mesh.name}")
                new_mesh_name = rename_mesh(found_mesh.name)
                print(f"    - {new_mesh_name}")

                found_mesh.mesh_file = rename_mesh_file(found_mesh.mesh_file)
                if ".vtp" in found_mesh.mesh_file:
                    found_mesh.mesh_file = found_mesh.mesh_file.replace('.vtp','.obj')
                found_mesh.name = new_mesh_name

            # found_frame.mesh_file = rename_mesh(found_frame.mesh_file)
            # if ".vtp" in found_frame.mesh_file:
            #     found_frame.mesh_file = found_frame.mesh_file.replace('.vtp','.obj')
            # found_frame.name = new_found_frame

# Joints
arm_joint_set = arm_model.model.joint_set.objects


# Serialize back
config = SerializerConfig(indent="  ")
serializer = XmlSerializer(context=parser.context, config=config)
new_xml = serializer.render(arm_model)

output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
path = Path(output_file)
with path.open("w") as fp:
    serializer.write(fp, arm_model)
print("arm mirror finished!")
