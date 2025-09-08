from dataclasses import dataclass, field
from decimal import Decimal
from typing import Optional, Union


@dataclass
class ActiveForceLengthCurve:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    minimum_value: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class Appearance:
    visible: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    opacity: Optional[int] = field(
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


@dataclass
class ComponentSet:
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
class ConditionalPathPoint:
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
    socket_coordinate: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    range: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class Constant:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    value: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class ConstraintSet:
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
class ContactGeometrySet:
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
    default_speed_value: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    range: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    clamped: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    locked: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    prescribed_function: Optional[object] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass
class FiberForceLengthCurve:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    value: str = field(
        default="",
        metadata={
            "required": True,
        },
    )


@dataclass
class ForceVelocityCurve:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    concentric_slope_at_vmax: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    concentric_slope_near_vmax: Optional[float] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    isometric_slope: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    eccentric_slope_at_vmax: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    eccentric_slope_near_vmax: Optional[Decimal] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    max_eccentric_velocity_force_multiplier: Optional[Decimal] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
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
class LinearFunction:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    coefficients: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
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
class ObjectGroup:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    members: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class PathPoint:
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


@dataclass
class PathWrapSet:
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
class ProbeSet:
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
class SimmSpline:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    x: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    y: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class TendonForceLengthCurve:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    value: str = field(
        default="",
        metadata={
            "required": True,
        },
    )


@dataclass
class WrapObjectSet:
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
class Mesh:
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
    mesh_file: Optional[str] = field(
        default=None,
        metadata={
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
    frame_geometry: Optional[FrameGeometry] = field(
        default=None,
        metadata={
            "name": "FrameGeometry",
            "type": "Element",
            "required": True,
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


@dataclass
class TransformAxis:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    coordinates: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    axis: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    constant: Optional[Constant] = field(
        default=None,
        metadata={
            "name": "Constant",
            "type": "Element",
        },
    )
    linear_function: Optional[LinearFunction] = field(
        default=None,
        metadata={
            "name": "LinearFunction",
            "type": "Element",
        },
    )
    simm_spline: Optional[SimmSpline] = field(
        default=None,
        metadata={
            "name": "SimmSpline",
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
class Groups:
    class Meta:
        name = "groups"

    object_group: list[ObjectGroup] = field(
        default_factory=list,
        metadata={
            "name": "ObjectGroup",
            "type": "Element",
            "min_occurs": 1,
        },
    )


@dataclass
class XLocation:
    class Meta:
        name = "x_location"

    simm_spline: Optional[SimmSpline] = field(
        default=None,
        metadata={
            "name": "SimmSpline",
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class YLocation:
    class Meta:
        name = "y_location"

    simm_spline: Optional[SimmSpline] = field(
        default=None,
        metadata={
            "name": "SimmSpline",
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class ZLocation:
    class Meta:
        name = "z_location"

    simm_spline: Optional[SimmSpline] = field(
        default=None,
        metadata={
            "name": "SimmSpline",
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class MovingPathPoint:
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
    socket_x_coordinate: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    socket_y_coordinate: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    socket_z_coordinate: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    x_location: Optional[XLocation] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    y_location: Optional[YLocation] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    z_location: Optional[ZLocation] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class SpatialTransform:
    transform_axis: list[TransformAxis] = field(
        default_factory=list,
        metadata={
            "name": "TransformAxis",
            "type": "Element",
            "min_occurs": 1,
        },
    )


@dataclass
class AttachedGeometry:
    class Meta:
        name = "attached_geometry"

    mesh: list[Mesh] = field(
        default_factory=list,
        metadata={
            "name": "Mesh",
            "type": "Element",
            "min_occurs": 1,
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
class Body:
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
    attached_geometry: Optional[AttachedGeometry] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    wrap_object_set: Optional[WrapObjectSet] = field(
        default=None,
        metadata={
            "name": "WrapObjectSet",
            "type": "Element",
            "required": True,
        },
    )
    mass: Optional[Union[Decimal, float]] = field(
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
            "required": True,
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
class CustomJoint:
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
    spatial_transform: Optional[SpatialTransform] = field(
        default=None,
        metadata={
            "name": "SpatialTransform",
            "type": "Element",
            "required": True,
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
    attached_geometry: Optional[AttachedGeometry] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    wrap_object_set: Optional[WrapObjectSet] = field(
        default=None,
        metadata={
            "name": "WrapObjectSet",
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class Objects:
    class Meta:
        name = "objects"

    path_point: list[PathPoint] = field(
        default_factory=list,
        metadata={
            "name": "PathPoint",
            "type": "Element",
        },
    )
    conditional_path_point: list[ConditionalPathPoint] = field(
        default_factory=list,
        metadata={
            "name": "ConditionalPathPoint",
            "type": "Element",
        },
    )
    moving_path_point: Optional[MovingPathPoint] = field(
        default=None,
        metadata={
            "name": "MovingPathPoint",
            "type": "Element",
        },
    )
    millard2012_equilibrium_muscle: list["Millard2012EquilibriumMuscle"] = (
        field(
            default_factory=list,
            metadata={
                "name": "Millard2012EquilibriumMuscle",
                "type": "Element",
            },
        )
    )
    custom_joint: list[CustomJoint] = field(
        default_factory=list,
        metadata={
            "name": "CustomJoint",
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
    thelen2003_muscle: list["Thelen2003Muscle"] = field(
        default_factory=list,
        metadata={
            "name": "Thelen2003Muscle",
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
class ForceSet:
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
    groups: Optional[Groups] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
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


@dataclass
class PathPointSet:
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
class GeometryPath:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    path_point_set: Optional[PathPointSet] = field(
        default=None,
        metadata={
            "name": "PathPointSet",
            "type": "Element",
            "required": True,
        },
    )
    path_wrap_set: Optional[PathWrapSet] = field(
        default=None,
        metadata={
            "name": "PathWrapSet",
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
    gravity: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    credits: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    publications: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    length_units: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    force_units: Optional[str] = field(
        default=None,
        metadata={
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
    constraint_set: Optional[ConstraintSet] = field(
        default=None,
        metadata={
            "name": "ConstraintSet",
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
    contact_geometry_set: Optional[ContactGeometrySet] = field(
        default=None,
        metadata={
            "name": "ContactGeometrySet",
            "type": "Element",
            "required": True,
        },
    )
    probe_set: Optional[ProbeSet] = field(
        default=None,
        metadata={
            "name": "ProbeSet",
            "type": "Element",
            "required": True,
        },
    )
    component_set: Optional[ComponentSet] = field(
        default=None,
        metadata={
            "name": "ComponentSet",
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class Millard2012EquilibriumMuscle:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    applies_force: Optional[bool] = field(
        default=None,
        metadata={
            "name": "appliesForce",
            "type": "Element",
            "required": True,
        },
    )
    geometry_path: Optional[GeometryPath] = field(
        default=None,
        metadata={
            "name": "GeometryPath",
            "type": "Element",
            "required": True,
        },
    )
    optimal_force: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    max_isometric_force: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    optimal_fiber_length: Optional[Union[float, Decimal]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    tendon_slack_length: Optional[Union[Decimal, float]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    pennation_angle_at_optimal: Optional[Union[int, float, Decimal]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    max_contraction_velocity: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    active_force_length_curve: Optional[ActiveForceLengthCurve] = field(
        default=None,
        metadata={
            "name": "ActiveForceLengthCurve",
            "type": "Element",
            "required": True,
        },
    )
    force_velocity_curve: Optional[ForceVelocityCurve] = field(
        default=None,
        metadata={
            "name": "ForceVelocityCurve",
            "type": "Element",
            "required": True,
        },
    )
    fiber_force_length_curve: Optional[FiberForceLengthCurve] = field(
        default=None,
        metadata={
            "name": "FiberForceLengthCurve",
            "type": "Element",
            "required": True,
        },
    )
    tendon_force_length_curve: Optional[TendonForceLengthCurve] = field(
        default=None,
        metadata={
            "name": "TendonForceLengthCurve",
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


@dataclass
class Thelen2003Muscle:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    applies_force: Optional[bool] = field(
        default=None,
        metadata={
            "name": "appliesForce",
            "type": "Element",
            "required": True,
        },
    )
    geometry_path: Optional[GeometryPath] = field(
        default=None,
        metadata={
            "name": "GeometryPath",
            "type": "Element",
            "required": True,
        },
    )
    optimal_force: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    max_isometric_force: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    optimal_fiber_length: Optional[Union[float, Decimal]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    tendon_slack_length: Optional[Union[Decimal, float]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    pennation_angle_at_optimal: Optional[Union[int, float, Decimal]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    max_contraction_velocity: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    fmax_tendon_strain: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "FmaxTendonStrain",
            "type": "Element",
            "required": True,
        },
    )
    fmax_muscle_strain: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "FmaxMuscleStrain",
            "type": "Element",
            "required": True,
        },
    )
    kshape_active: Optional[float] = field(
        default=None,
        metadata={
            "name": "KshapeActive",
            "type": "Element",
            "required": True,
        },
    )
    kshape_passive: Optional[int] = field(
        default=None,
        metadata={
            "name": "KshapePassive",
            "type": "Element",
            "required": True,
        },
    )
    af: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "Af",
            "type": "Element",
            "required": True,
        },
    )
    flen: Optional[float] = field(
        default=None,
        metadata={
            "name": "Flen",
            "type": "Element",
            "required": True,
        },
    )
    activation_time_constant: Optional[float] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    deactivation_time_constant: Optional[Decimal] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
