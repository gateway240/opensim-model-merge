from dataclasses import dataclass, field
from decimal import Decimal
from typing import Optional, Union


@dataclass
class ControllerSet:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    objects: Optional[object] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    groups: Optional[object] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass
class Coordinate:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    default_value: Optional[Union[int, Decimal]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class ForceSet:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    objects: Optional[object] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    groups: Optional[object] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass
class FrameGeometry:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    socket_frame: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    scale_factors: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class Imu:
    class Meta:
        name = "IMU"

    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    socket_frame: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class Marker:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    socket_parent_frame: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    location: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    fixed: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass
class ModelDisplayHints:
    show_frames: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class SurfaceProperties:
    representation: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class Appearance:
    opacity: Optional[Union[int, Decimal]] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    color: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    surface_properties: Optional[SurfaceProperties] = field(
        default=None,
        metadata={
            "name": "SurfaceProperties",
            "type": "Element",
        },
    )


@dataclass
class Ground:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    frame_geometry: Optional[FrameGeometry] = field(
        default=None,
        metadata={
            "name": "FrameGeometry",
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class ModelVisualPreferences:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    model_display_hints: Optional[ModelDisplayHints] = field(
        default=None,
        metadata={
            "name": "ModelDisplayHints",
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class PhysicalOffsetFrame:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    components: Optional["Components"] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    frame_geometry: Optional[FrameGeometry] = field(
        default=None,
        metadata={
            "name": "FrameGeometry",
            "type": "Element",
            "required": True,
        },
    )
    attached_geometry: Optional["AttachedGeometry"] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    socket_parent: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    translation: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    orientation: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass
class Coordinates:
    class Meta:
        name = "coordinates"

    coordinate: list[Coordinate] = field(
        default_factory=list,
        metadata={
            "name": "Coordinate",
            "type": "Element",
            "min_occurs": 1,
        },
    )


@dataclass
class Brick:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    socket_frame: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    scale_factors: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    appearance: Optional[Appearance] = field(
        default=None,
        metadata={
            "name": "Appearance",
            "type": "Element",
            "required": True,
        },
    )
    half_lengths: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class ContactCylinder:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    socket_frame: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    orientation: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    appearance: Optional[Appearance] = field(
        default=None,
        metadata={
            "name": "Appearance",
            "type": "Element",
            "required": True,
        },
    )
    radius: Optional[float] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class Sphere:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    socket_frame: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    scale_factors: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    appearance: Optional[Appearance] = field(
        default=None,
        metadata={
            "name": "Appearance",
            "type": "Element",
            "required": True,
        },
    )
    radius: Optional[float] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class Frames:
    class Meta:
        name = "frames"

    physical_offset_frame: list[PhysicalOffsetFrame] = field(
        default_factory=list,
        metadata={
            "name": "PhysicalOffsetFrame",
            "type": "Element",
            "min_occurs": 1,
        },
    )


@dataclass
class BallJoint:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    socket_parent_frame: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    socket_child_frame: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    coordinates: Optional[Coordinates] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    frames: Optional[Frames] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class WeldJoint:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    socket_parent_frame: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    socket_child_frame: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    frames: Optional[Frames] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class Components:
    class Meta:
        name = "components"

    contact_cylinder: Optional[ContactCylinder] = field(
        default=None,
        metadata={
            "name": "ContactCylinder",
            "type": "Element",
        },
    )
    imu: Optional[Imu] = field(
        default=None,
        metadata={
            "name": "IMU",
            "type": "Element",
        },
    )
    physical_offset_frame: list[PhysicalOffsetFrame] = field(
        default_factory=list,
        metadata={
            "name": "PhysicalOffsetFrame",
            "type": "Element",
        },
    )


@dataclass
class Cylinder:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    components: Optional[Components] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    socket_frame: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    scale_factors: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    appearance: Optional[Appearance] = field(
        default=None,
        metadata={
            "name": "Appearance",
            "type": "Element",
            "required": True,
        },
    )
    radius: Optional[float] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    half_height: Optional[Union[float, Decimal]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class AttachedGeometry:
    class Meta:
        name = "attached_geometry"

    brick: Optional[Brick] = field(
        default=None,
        metadata={
            "name": "Brick",
            "type": "Element",
        },
    )
    sphere: Optional[Sphere] = field(
        default=None,
        metadata={
            "name": "Sphere",
            "type": "Element",
        },
    )
    cylinder: Optional[Cylinder] = field(
        default=None,
        metadata={
            "name": "Cylinder",
            "type": "Element",
        },
    )


@dataclass
class Body:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    components: Optional[Components] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    frame_geometry: Optional[FrameGeometry] = field(
        default=None,
        metadata={
            "name": "FrameGeometry",
            "type": "Element",
            "required": True,
        },
    )
    attached_geometry: Optional[AttachedGeometry] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    mass: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    mass_center: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    inertia: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class Objects:
    class Meta:
        name = "objects"

    weld_joint: list[WeldJoint] = field(
        default_factory=list,
        metadata={
            "name": "WeldJoint",
            "type": "Element",
            "sequence": 1,
        },
    )
    ball_joint: list[BallJoint] = field(
        default_factory=list,
        metadata={
            "name": "BallJoint",
            "type": "Element",
            "sequence": 1,
        },
    )
    marker: list[Marker] = field(
        default_factory=list,
        metadata={
            "name": "Marker",
            "type": "Element",
        },
    )
    body: list[Body] = field(
        default_factory=list,
        metadata={
            "name": "Body",
            "type": "Element",
        },
    )


@dataclass
class BodySet:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    objects: Optional[Objects] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    groups: Optional[object] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass
class JointSet:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    objects: Optional[Objects] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    groups: Optional[object] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass
class MarkerSet:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    objects: Optional[Objects] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    groups: Optional[object] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass
class Model:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    ground: Optional[Ground] = field(
        default=None,
        metadata={
            "name": "Ground",
            "type": "Element",
            "required": True,
        },
    )
    body_set: Optional[BodySet] = field(
        default=None,
        metadata={
            "name": "BodySet",
            "type": "Element",
            "required": True,
        },
    )
    joint_set: Optional[JointSet] = field(
        default=None,
        metadata={
            "name": "JointSet",
            "type": "Element",
            "required": True,
        },
    )
    controller_set: Optional[ControllerSet] = field(
        default=None,
        metadata={
            "name": "ControllerSet",
            "type": "Element",
            "required": True,
        },
    )
    force_set: Optional[ForceSet] = field(
        default=None,
        metadata={
            "name": "ForceSet",
            "type": "Element",
            "required": True,
        },
    )
    marker_set: Optional[MarkerSet] = field(
        default=None,
        metadata={
            "name": "MarkerSet",
            "type": "Element",
            "required": True,
        },
    )
    model_visual_preferences: Optional[ModelVisualPreferences] = field(
        default=None,
        metadata={
            "name": "ModelVisualPreferences",
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class OpenSimDocument:
    version: Optional[int] = field(
        default=None,
        metadata={
            "name": "Version",
            "type": "Attribute",
            "required": True,
        },
    )
    model: Optional[Model] = field(
        default=None,
        metadata={
            "name": "Model",
            "type": "Element",
            "required": True,
        },
    )
