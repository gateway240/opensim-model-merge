from pathlib import Path
from typing import Dict, List

from lxml import etree
from xsdata.formats.dataclass.parsers import XmlParser
from xsdata.formats.dataclass.serializers import XmlSerializer
from xsdata.formats.dataclass.serializers.config import SerializerConfig

from ..osim_schema import OpenSimDocument


def deep_update_element(
    orig_elem: etree._Element, updated_elem: etree._Element
) -> None:
    """
    Recursively update orig_elem to match updated_elem,
    preserving comments and removing elements missing in updated_elem.
    """
    # Update attributes of the element
    orig_elem.attrib.clear()
    orig_elem.attrib.update(updated_elem.attrib)

    # Update text and tail
    orig_elem.text = updated_elem.text
    orig_elem.tail = updated_elem.tail

    # Build maps from tag + key (if any) to children for both elements
    # Here, we assume tag name + possibly an identifying attribute as key
    # You may adjust the key depending on your schema; here, no key is used
    def children_key_map(elem: etree._Element) -> Dict[str, List[etree._Element]]:
        d: Dict[str, List[etree._Element]] = {}
        for child in elem:
            if isinstance(child, etree._Comment):
                # Comments won't be keyed for matching elements
                continue
            key: str = child.tag
            # Example: If you have an ID attribute, use it:
            # key = (child.tag, child.get('id'))
            # but for now just tag + position for uniqueness
            # to handle multiple same-tag children, we need a more complex approach
            d.setdefault(key, []).append(child)
        return d

    orig_map = children_key_map(orig_elem)
    updated_map = children_key_map(updated_elem)

    # Remove elements in orig that are not in updated
    for tag, orig_children in orig_map.items():
        updated_children = updated_map.get(tag, [])
        # Remove extra orig children beyond updated
        if len(orig_children) > len(updated_children):
            for child_to_remove in orig_children[len(updated_children) :]:
                orig_elem.remove(child_to_remove)

    # Now update existing and add new
    for tag, updated_children in updated_map.items():
        orig_children = orig_map.get(tag, [])

        # Update existing children
        for i in range(min(len(orig_children), len(updated_children))):
            deep_update_element(orig_children[i], updated_children[i])

        # Append new children if any
        for new_child in updated_children[len(orig_children) :]:
            # Insert the new child preserving comments?
            # Cloning new_child before inserting
            orig_elem.append(new_child)

    # Preserve comments: Comments are not updated above.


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
    parser = etree.XMLParser(remove_comments=False)
    tree = etree.parse(input_path, parser)
    root = tree.getroot()
    # Serialize back
    config = SerializerConfig(indent="  ")
    serializer = XmlSerializer(config=config)

    updated_xml_str = serializer.render(opensim_doc)
    updated_root = etree.fromstring(updated_xml_str.encode("utf-8"))

    deep_update_element(root, updated_root)

    path = Path(output_path)
    tree.write(path, pretty_print=True, encoding="utf-8", xml_declaration=True)
    # with path.open("w") as fp:

    #     serializer.write(fp, opensim_doc)
    return
