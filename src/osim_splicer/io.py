from pathlib import Path

from xsdata.formats.dataclass.parsers import XmlParser
from xsdata.formats.dataclass.serializers import XmlSerializer
from xsdata.formats.dataclass.serializers.config import SerializerConfig

from ..osim_schema import OpenSimDocument

# Parse XML
parser = XmlParser()


def read_opensim_doc(model_path: str) -> OpenSimDocument:
    opensim_doc: OpenSimDocument = parser.parse(model_path, OpenSimDocument)
    return opensim_doc


def write_opensim_doc(opensim_doc: OpenSimDocument, output_path: str) -> None:
    # Serialize back
    config = SerializerConfig(indent="  ")
    serializer = XmlSerializer(context=parser.context, config=config)
    new_xml = serializer.render(opensim_doc)

    path = Path(output_path)
    with path.open("w") as fp:
        serializer.write(fp, new_xml)
    return
