from pathlib import Path

from lxml import etree
from lxml.etree import CommentBase, _Element
from xsdata.formats.dataclass.parsers import XmlParser
from xsdata.formats.dataclass.serializers import XmlSerializer
from xsdata.formats.dataclass.serializers.config import SerializerConfig

from ..osim_schema import OpenSimDocument


def deep_update_element(src_elem: _Element, updated_elem: _Element) -> None:
    """
    Recursively updates the attributes and text content of `src_elem`
    based on `updated_elem`, skipping comments and non-element nodes.

    Args:
        src_elem (_Element): The original lxml element to update.
        updated_elem (_Element): The updated lxml element to copy from.
    """
    # Only proceed for actual Element nodes (skip comments, etc.)
    if not (isinstance(src_elem, _Element) and isinstance(updated_elem, _Element)):
        return

    # Extra guard: Skip lxml comment nodes (they are _Element, but special)
    if isinstance(src_elem, CommentBase) or isinstance(updated_elem, CommentBase):
        return

    # Skip if tags don't match — avoids mismatched update issues
    if src_elem.tag != updated_elem.tag:
        return

    # Update attributes — check if mutable first
    if hasattr(src_elem.attrib, "update"):
        src_elem.attrib.clear()
        src_elem.attrib.update(updated_elem.attrib)

    # Update text
    src_elem.text = updated_elem.text

    # Recurse over children
    for src_child, updated_child in zip(src_elem, updated_elem):
        deep_update_element(src_child, updated_child)


def read_opensim_doc(model_path: str) -> OpenSimDocument:
    # Parse XML
    parser = XmlParser()
    opensim_doc: OpenSimDocument = parser.parse(model_path, OpenSimDocument)
    return opensim_doc


def write_opensim_doc(opensim_doc: OpenSimDocument, output_path: str) -> None:
    config = SerializerConfig(indent="  ")
    serializer = XmlSerializer(config=config)

    path = Path(output_path)
    with path.open("w") as fp:
        serializer.write(fp, opensim_doc)
    return


def write_opensim_doc_full(
    opensim_doc: OpenSimDocument, output_path: str, input_path: str
) -> None:
    # Step 1: Load original XML using lxml to preserve comments
    parser = etree.XMLParser(remove_comments=False)
    tree = etree.parse(input_path, parser)
    root = tree.getroot()
    # Serialize back
    config = SerializerConfig(indent="  ")
    serializer = XmlSerializer(config=config)

    updated_xml_str = serializer.render(opensim_doc)
    # Step 6: Parse updated XML string back into lxml
    updated_root = etree.fromstring(updated_xml_str.encode("utf-8"))

    # Step 7: Replace only the relevant data in original tree
    # You can choose to do this more surgically; here's a direct replacement
    # Start from root
    deep_update_element(root, updated_root)

    path = Path(output_path)
    tree.write(path, pretty_print=True, encoding="utf-8", xml_declaration=True)
    # with path.open("w") as fp:

    #     serializer.write(fp, opensim_doc)
    return
