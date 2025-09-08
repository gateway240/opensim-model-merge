import os
import xmlschema

from pprint import pprint

models_dir = "models"
opensack_model = os.path.join(models_dir, "opensack_with_markers.osim")
base_model = os.path.join(models_dir, "gait2392_thelen2003muscle.osim")

opensim_schema = xmlschema.XMLSchema("opensim-schema.xsd")
opensack_schema = xmlschema.XMLSchema("opensack-schema.xsd")

my_schema = opensim_schema

my_schema.validate(opensack_model)
pprint(my_schema.to_dict(opensack_model))

