import os
from pathlib import Path
from dataclasses import fields

from osim_schema import OpenSimDocument, Body, Objects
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
base_model_name = "gait2392_thelen2003muscle"
base_opensack_name = "opensack_with_markers"
# base_model_name = "gait2392_millard2012muscle"
ext_osim = "osim"
opensack_model = os.path.join(models_dir, f"{base_opensack_name}.{ext_osim}")
base_model = os.path.join(models_dir, f"{base_model_name}.{ext_osim}")
# Parse XML

parser = XmlParser()
opensim_model: OpenSimDocument = parser.parse(base_model, OpenSimDocument)
opensack_model: OpenSimDocument = parser.parse(opensack_model, OpenSimDocument)

# Modify
new_model_name = f"{base_model_name}_{base_opensack_name}"
opensim_model.model.name = new_model_name
opensack_body_set = opensack_model.model.body_set.objects.body
opensim_model.model.body_set.objects.body.extend(opensack_body_set)

extend_objects(opensim_model.model.joint_set.objects, opensack_model.model.joint_set.objects)

# Serialize back
config = SerializerConfig(indent="  ")
serializer = XmlSerializer(context=parser.context, config=config)
new_xml = serializer.render(opensim_model)
# print(new_xml)


output_file = os.path.join(output_dir,f"{new_model_name}.{ext_osim}")
path = Path(output_file)
with path.open("w") as fp:
    serializer.write(fp, opensim_model)