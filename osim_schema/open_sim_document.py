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
    value: Optional[Union[Decimal, int]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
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
    default_value: Optional[Union[int, Decimal, float]] = field(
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
        },
    )
    range: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    clamped: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    locked: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    prescribed_function: Optional[object] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    prescribed: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    is_free_to_satisfy_constraints: Optional[bool] = field(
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
class LinearFunction:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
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
class PathWrap:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    wrap_object: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    method: Optional[str] = field(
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
class SurfaceProperties:
    representation: Optional[int] = field(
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
class Umberger2010MuscleMetabolicsProbeMetabolicMuscleParameter:
    class Meta:
        name = "Umberger2010MuscleMetabolicsProbe_MetabolicMuscleParameter"

    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    ratio_slow_twitch_fibers: Optional[float] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    use_provided_muscle_mass: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    provided_muscle_mass: Optional[Union[Decimal, float]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class WrapEllipsoid:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    active: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    xyz_body_rotation: Optional[str] = field(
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
    quadrant: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    dimensions: Optional[str] = field(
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
    opacity: Optional[Union[float, Decimal, int]] = field(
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
    simm_spline: Optional[SimmSpline] = field(
        default=None,
        metadata={
            "name": "SimmSpline",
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
class CoupledCoordinatesFunction:
    class Meta:
        name = "coupled_coordinates_function"

    linear_function: Optional[LinearFunction] = field(
        default=None,
        metadata={
            "name": "LinearFunction",
            "type": "Element",
            "required": True,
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
class CoordinateCouplerConstraint:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    is_enforced: Optional[bool] = field(
        default=None,
        metadata={
            "name": "isEnforced",
            "type": "Element",
            "required": True,
        },
    )
    coupled_coordinates_function: Optional[CoupledCoordinatesFunction] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    independent_coordinate_names: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    dependent_coordinate_name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    scale_factor: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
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
class WrapCylinder:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    active: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    xyz_body_rotation: Optional[str] = field(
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
    quadrant: Optional[str] = field(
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
    radius: Optional[Union[Decimal, float]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    length: Optional[Union[Decimal, float]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )


@dataclass
class WrapSphere:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    active: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    xyz_body_rotation: Optional[str] = field(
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
    quadrant: Optional[str] = field(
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
    radius: Optional[Decimal] = field(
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
class WeldConstraint:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    is_enforced: Optional[bool] = field(
        default=None,
        metadata={
            "name": "isEnforced",
            "type": "Element",
            "required": True,
        },
    )
    socket_frame1: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    socket_frame2: Optional[str] = field(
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

    physical_offset_frame: list[PhysicalOffsetFrame] = field(
        default_factory=list,
        metadata={
            "name": "PhysicalOffsetFrame",
            "type": "Element",
        },
    )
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
class Objects:
    class Meta:
        name = "objects"

    path_point: list[PathPoint] = field(
        default_factory=list,
        metadata={
            "name": "PathPoint",
            "type": "Element",
            "sequence": 1,
        },
    )
    conditional_path_point: list[ConditionalPathPoint] = field(
        default_factory=list,
        metadata={
            "name": "ConditionalPathPoint",
            "type": "Element",
            "sequence": 2,
        },
    )
    moving_path_point: Optional[MovingPathPoint] = field(
        default=None,
        metadata={
            "name": "MovingPathPoint",
            "type": "Element",
        },
    )
    coordinate_coupler_constraint: list[CoordinateCouplerConstraint] = field(
        default_factory=list,
        metadata={
            "name": "CoordinateCouplerConstraint",
            "type": "Element",
            "sequence": 1,
        },
    )
    weld_constraint: list[WeldConstraint] = field(
        default_factory=list,
        metadata={
            "name": "WeldConstraint",
            "type": "Element",
            "sequence": 2,
        },
    )
    weld_joint: list[WeldJoint] = field(
        default_factory=list,
        metadata={
            "name": "WeldJoint",
            "type": "Element",
            "sequence": 1,
        },
    )
    custom_joint: list[CustomJoint] = field(
        default_factory=list,
        metadata={
            "name": "CustomJoint",
            "type": "Element",
            "sequence": 1,
        },
    )
    wrap_sphere: list[WrapSphere] = field(
        default_factory=list,
        metadata={
            "name": "WrapSphere",
            "type": "Element",
            "sequence": 1,
        },
    )
    wrap_cylinder: list[WrapCylinder] = field(
        default_factory=list,
        metadata={
            "name": "WrapCylinder",
            "type": "Element",
            "sequence": 2,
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
    body: list["Body"] = field(
        default_factory=list,
        metadata={
            "name": "Body",
            "type": "Element",
        },
    )
    umberger2010_muscle_metabolics_probe_metabolic_muscle_parameter: list[
        Umberger2010MuscleMetabolicsProbeMetabolicMuscleParameter
    ] = field(
        default_factory=list,
        metadata={
            "name": "Umberger2010MuscleMetabolicsProbe_MetabolicMuscleParameter",
            "type": "Element",
        },
    )
    umberger2010_muscle_metabolics_probe: Optional[
        "Umberger2010MuscleMetabolicsProbe"
    ] = field(
        default=None,
        metadata={
            "name": "Umberger2010MuscleMetabolicsProbe",
            "type": "Element",
        },
    )
    path_wrap: list[PathWrap] = field(
        default_factory=list,
        metadata={
            "name": "PathWrap",
            "type": "Element",
        },
    )
    schutte1993_muscle_deprecated: list["Schutte1993MuscleDeprecated"] = field(
        default_factory=list,
        metadata={
            "name": "Schutte1993Muscle_Deprecated",
            "type": "Element",
        },
    )
    wrap_ellipsoid: Optional[WrapEllipsoid] = field(
        default=None,
        metadata={
            "name": "WrapEllipsoid",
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
    thelen2003_muscle: list["Thelen2003Muscle"] = field(
        default_factory=list,
        metadata={
            "name": "Thelen2003Muscle",
            "type": "Element",
        },
    )
    marker: list[Marker] = field(
        default_factory=list,
        metadata={
            "name": "Marker",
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
class ConstraintSet:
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
class PathWrapSet:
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
class ProbeSet:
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
class Umberger2010MuscleMetabolicsProbeMetabolicMuscleParameterSet:
    class Meta:
        name = "Umberger2010MuscleMetabolicsProbe_MetabolicMuscleParameterSet"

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
class WrapObjectSet:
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
    mesh: list[Mesh] = field(
        default_factory=list,
        metadata={
            "name": "Mesh",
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
        },
    )
    wrap_object_set: Optional[WrapObjectSet] = field(
        default=None,
        metadata={
            "name": "WrapObjectSet",
            "type": "Element",
        },
    )
    mass: Optional[Union[int, float, Decimal, str]] = field(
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
class GeometryPath:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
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
        },
    )
    wrap_object_set: Optional[WrapObjectSet] = field(
        default=None,
        metadata={
            "name": "WrapObjectSet",
            "type": "Element",
        },
    )


@dataclass
class Umberger2010MuscleMetabolicsProbe:
    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
    enabled: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    probe_operation: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    initial_conditions_for_integration: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    activation_maintenance_rate_on: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    shortening_rate_on: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    basal_rate_on: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    mechanical_work_rate_on: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    aerobic_factor: Optional[float] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    report_total_metabolics_only: Optional[bool] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    umberger2010_muscle_metabolics_probe_metabolic_muscle_parameter_set: Optional[
        Umberger2010MuscleMetabolicsProbeMetabolicMuscleParameterSet
    ] = field(
        default=None,
        metadata={
            "name": "Umberger2010MuscleMetabolicsProbe_MetabolicMuscleParameterSet",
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
class Schutte1993MuscleDeprecated:
    class Meta:
        name = "Schutte1993Muscle_Deprecated"

    name: Optional[str] = field(
        default=None,
        metadata={
            "type": "Attribute",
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
    max_isometric_force: Optional[int] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    optimal_fiber_length: Optional[Union[Decimal, float]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    tendon_slack_length: Optional[Union[float, Decimal]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    pennation_angle_at_optimal: Optional[Union[float, Decimal, int]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    activation1: Optional[Union[Decimal, float]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    activation2: Optional[Union[Decimal, float]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    simm_spline: Optional[SimmSpline] = field(
        default=None,
        metadata={
            "name": "SimmSpline",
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
    min_control: Optional[float] = field(
        default=None,
        metadata={
            "type": "Element",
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
        },
    )
    max_isometric_force: Optional[Union[int, float]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    optimal_fiber_length: Optional[Union[float, Decimal, int]] = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    tendon_slack_length: Optional[Union[Decimal, float, int]] = field(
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


@dataclass
class Defaults:
    class Meta:
        name = "defaults"

    thelen2003_muscle: Optional[Thelen2003Muscle] = field(
        default=None,
        metadata={
            "name": "Thelen2003Muscle",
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
    defaults: Optional[Defaults] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    ground: Optional[Ground] = field(
        default=None,
        metadata={
            "name": "Ground",
            "type": "Element",
        },
    )
    gravity: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    credits: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    publications: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    length_units: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    force_units: Optional[str] = field(
        default=None,
        metadata={
            "type": "Element",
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
        },
    )
    constraint_set: Optional[ConstraintSet] = field(
        default=None,
        metadata={
            "name": "ConstraintSet",
            "type": "Element",
        },
    )
    force_set: Optional[ForceSet] = field(
        default=None,
        metadata={
            "name": "ForceSet",
            "type": "Element",
        },
    )
    marker_set: Optional[MarkerSet] = field(
        default=None,
        metadata={
            "name": "MarkerSet",
            "type": "Element",
        },
    )
    contact_geometry_set: Optional[ContactGeometrySet] = field(
        default=None,
        metadata={
            "name": "ContactGeometrySet",
            "type": "Element",
        },
    )
    probe_set: Optional[ProbeSet] = field(
        default=None,
        metadata={
            "name": "ProbeSet",
            "type": "Element",
        },
    )
    component_set: Optional[ComponentSet] = field(
        default=None,
        metadata={
            "name": "ComponentSet",
            "type": "Element",
        },
    )
    model_visual_preferences: Optional[ModelVisualPreferences] = field(
        default=None,
        metadata={
            "name": "ModelVisualPreferences",
            "type": "Element",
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
