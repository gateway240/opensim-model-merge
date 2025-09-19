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



models_dir = "models"
output_dir = "output"
arm_model_name = "das3_v40600"
suffix = "right_rename"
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
rename_body_pairs = [
    # ("hand_r", "hand_r"),
    ("clavicle_1", "clavicle_1_r"),
    ("clavicle_2", "clavicle_2_r"),
    # ("humerus_r", "humerus_r"),
    ("humerus_1", "humerus_1_r"),
    ("humerus_2", "humerus_2_r"),
    # ("radius_r", "radius_r"),
    ("scapula_1", "scapula_1_r"),
    ("scapula_2", "scapula_2_r"),
    # ("scapula_r", "scapula_r"),
    # ("humerus_r", "humerus_r"),
    # Add more
]

rename_joint_pairs = [
    ("sc1", "sc1_r", "SC_y", "SC_r_y"),
    ("sc2", "sc2_r", "SC_z", "SC_r_z"),
    ("sc3", "sc3_r", "SC_x", "SC_r_x"),
    ("rc", "rc_r", "", ""),
    ("ac1", "ac1_r", "AC_y", "AC_r_y"),
    ("ac2", "ac2_r", "AC_z", "AC_r_z"),
    ("ac3", "ac3_r", "AC_x", "AC_r_x"),
    ("gh1", "gh1_r", "GH_y", "GH_r_y"),
    ("gh2", "gh2_r", "GH_z", "GH_r_z"),
    ("gh3", "gh3_r", "GH_yy", "GH_r_yy"),
    ("hu", "hu_r", "EL_x", "EL_r_x"),
    ("ur", "ur_r", "PS_y", "PS_r_y"),
]

for old_name, new_name in rename_body_pairs:
    rename_body_and_references(arm_model.model, old_name, new_name)


for (
    old_joint_name,
    new_joint_name,
    old_coord_name,
    new_coord_name,
) in rename_joint_pairs:
    bulk_rename_joints_and_coordinates(
        arm_model.model,
        old_joint_name,
        new_joint_name,
        old_coord_name,
        new_coord_name,
    )


# Serialize back
config = SerializerConfig(indent="  ")
serializer = XmlSerializer(context=parser.context, config=config)
new_xml = serializer.render(arm_model)

output_file = os.path.join(output_dir, f"{new_model_name}.{ext_osim}")
path = Path(output_file)
with path.open("w") as fp:
    serializer.write(fp, arm_model)
print(f"arm rename finished! wrote {output_file}")
