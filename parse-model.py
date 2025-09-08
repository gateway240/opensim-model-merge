import os

from generated import OpenSimDocument
from xsdata.formats.dataclass.parsers import XmlParser
from xsdata.formats.dataclass.serializers import XmlSerializer

models_dir = "models"
opensack_model = os.path.join(models_dir, "opensack_with_markers.osim")
base_model = os.path.join(models_dir, "gait2392_thelen2003muscle.osim")
# Parse XML
parser = XmlParser()
opensim_doc = parser.parse(opensack_model, OpenSimDocument)

# Modify
opensim_doc.model.name = "new_model"
# ground.attached_geometry.mesh.append(
#     Mesh(filename="added_mesh.obj")
# )

# Serialize back
serializer = XmlSerializer()
new_xml = serializer.render(opensim_doc)
print(new_xml)
