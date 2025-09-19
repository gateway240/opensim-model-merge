import os
from pathlib import Path
from dataclasses import fields
from typing import List, TypeVar, Optional

from osim_schema import (
    OpenSimDocument,
    Body,
    JointSet,
    CustomJoint,
    PhysicalOffsetFrame,
    Objects,
    Groups,
)
from xsdata.formats.dataclass.parsers import XmlParser
from xsdata.formats.dataclass.serializers import XmlSerializer
from xsdata.formats.dataclass.serializers.config import SerializerConfig


def extend_objects(dst: Objects, src: Objects):
    for field_info in fields(Objects):
        src_val = getattr(src, field_info.name)
        dst_val = getattr(dst, field_info.name)

        # Extend only if both are lists
        if isinstance(src_val, list) and isinstance(dst_val, list):
            dst_val.extend(src_val)


models_dir = "models"
output_dir = "output"
base_model_name = "das3_v40600"
suffix = "no_muscles_right"
ext_osim = "osim"
base_model = os.path.join(models_dir, f"{base_model_name}.{ext_osim}")
# Parse XML

parser = XmlParser()
opensim_model: OpenSimDocument = parser.parse(base_model, OpenSimDocument)

# Modify
new_model_name = f"{base_model_name}_{suffix}"
opensim_model.model.name = new_model_name
opensim_model.version = 40600
# Clear Muscles and Forces
opensim_model.model.force_set.objects = Objects()
opensim_model.model.force_set.groups = Groups()
opensim_model.model.probe_set.objects = Objects()
# Clear defaults block
opensim_model.model.defaults = None

# Create left and right side version

# Serialize back
config = SerializerConfig(indent="  ")
serializer = XmlSerializer(context=parser.context, config=config)
new_xml = serializer.render(opensim_model)
# print(new_xml)


output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
path = Path(output_file)
with path.open("w") as fp:
    serializer.write(fp, opensim_model)
