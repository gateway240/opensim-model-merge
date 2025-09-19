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

models_dir = "models"
output_dir = "output"
base_model_name = "gait2392_thelen2003muscle"
suffix = "no_muscles"
ext_osim = "osim"
base_model = os.path.join(models_dir, f"{base_model_name}.{ext_osim}")
# Parse XML

parser = XmlParser()
opensim_model: OpenSimDocument = parser.parse(base_model, OpenSimDocument)

# Modify
new_model_name = f"{base_model_name}_{suffix}"
opensim_model.model.name = new_model_name
# Clear Muscles and Forces
opensim_model.model.force_set.objects = Objects()
opensim_model.model.force_set.groups = Groups()


# Serialize back
config = SerializerConfig(indent="  ")
serializer = XmlSerializer(context=parser.context, config=config)
new_xml = serializer.render(opensim_model)
# print(new_xml)


output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
path = Path(output_file)
with path.open("w") as fp:
    serializer.write(fp, opensim_model)
