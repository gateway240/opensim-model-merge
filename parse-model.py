import os
from pathlib import Path

from osim_schema import OpenSimDocument
from xsdata.formats.dataclass.parsers import XmlParser
from xsdata.formats.dataclass.serializers import XmlSerializer
from xsdata.formats.dataclass.serializers.config import SerializerConfig

models_dir = "models"
output_dir = "output"
base_model_name = "gait2392_thelen2003muscle"
base_opensack_name = "opensack_with_markers"
# base_model_name = "gait2392_millard2012muscle"
ext_xml = "xml"
ext_osim = "osim"
opensack_model = os.path.join(models_dir, f"{base_opensack_name}.{ext_xml}")
base_model = os.path.join(models_dir, f"{base_model_name}.{ext_xml}")
# Parse XML

parser = XmlParser()
opensim_doc = parser.parse(base_model, OpenSimDocument)

# Modify
opensim_doc.model.name = "new_model"
# ground.attached_geometry.mesh.append(
#     Mesh(filename="added_mesh.obj")
# )

# Serialize back
config = SerializerConfig(indent="  ")
serializer = XmlSerializer(context=parser.context, config=config)
new_xml = serializer.render(opensim_doc)
print(new_xml)


output_file = os.path.join(output_dir,f"{base_model_name}-output.{ext_osim}")
path = Path(output_file)
with path.open("w") as fp:
    serializer.write(fp, opensim_doc)