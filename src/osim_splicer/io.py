from pathlib import Path

from xsdata.formats.dataclass.parsers import XmlParser
from xsdata.formats.dataclass.serializers import XmlSerializer
from xsdata.formats.dataclass.serializers.config import SerializerConfig

from ..osim_schema import OpenSimDocument


def read_opensim_doc(model_path: str) -> OpenSimDocument:
    # Parse XML
    parser = XmlParser()
    opensim_doc: OpenSimDocument = parser.parse(model_path, OpenSimDocument)
    return opensim_doc


def write_opensim_doc(opensim_doc: OpenSimDocument, output_path: str) -> None:
    # Serialize back
    config = SerializerConfig(indent="  ")
    serializer = XmlSerializer(config=config)

    path = Path(output_path)
    with path.open("w") as fp:
        serializer.write(fp, opensim_doc)
    return
