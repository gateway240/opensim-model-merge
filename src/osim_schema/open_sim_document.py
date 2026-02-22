from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal


@dataclass(kw_only=True)
class ActiveForceLengthCurve:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    minimum_value: int = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class ComponentSet:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    objects: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    groups: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class ConditionalPathPoint:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_parent_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    location: str = field(
        metadata={
            "type": "Element",
        }
    )
    socket_coordinate: str = field(
        metadata={
            "type": "Element",
        }
    )
    range: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Constant:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    value: Decimal | int = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class ContactGeometrySet:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    objects: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    groups: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class ControllerSet:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    objects: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    groups: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class Coordinate:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    default_value: int | Decimal | float = field(
        metadata={
            "type": "Element",
        }
    )
    default_speed_value: None | int = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    range: None | str = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    clamped: None | bool = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    locked: None | bool = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    prescribed_function: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    prescribed: None | bool = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    is_free_to_satisfy_constraints: None | bool = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class CoordinateLimitForce:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    applies_force: bool = field(
        metadata={
            "name": "appliesForce",
            "type": "Element",
        }
    )
    coordinate: str = field(
        metadata={
            "type": "Element",
        }
    )
    upper_stiffness: int = field(
        metadata={
            "type": "Element",
        }
    )
    upper_limit: int = field(
        metadata={
            "type": "Element",
        }
    )
    lower_stiffness: int = field(
        metadata={
            "type": "Element",
        }
    )
    lower_limit: int = field(
        metadata={
            "type": "Element",
        }
    )
    damping: int = field(
        metadata={
            "type": "Element",
        }
    )
    transition: int = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class FiberForceLengthCurve:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    value: str = field(default="")


@dataclass(kw_only=True)
class ForceVelocityCurve:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    concentric_slope_at_vmax: int = field(
        metadata={
            "type": "Element",
        }
    )
    concentric_slope_near_vmax: float = field(
        metadata={
            "type": "Element",
        }
    )
    isometric_slope: int = field(
        metadata={
            "type": "Element",
        }
    )
    eccentric_slope_at_vmax: int = field(
        metadata={
            "type": "Element",
        }
    )
    eccentric_slope_near_vmax: Decimal = field(
        metadata={
            "type": "Element",
        }
    )
    max_eccentric_velocity_force_multiplier: Decimal = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class FrameGeometry:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    scale_factors: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Imu:
    class Meta:
        name = "IMU"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_frame: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class LinearFunction:
    name: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    coefficients: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Marker:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_parent_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    location: str = field(
        metadata={
            "type": "Element",
        }
    )
    fixed: None | bool = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class ModelDisplayHints:
    show_frames: bool = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class ObjectGroup:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    members: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class PathPoint:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_parent_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    location: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class PathWrap:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    wrap_object: str = field(
        metadata={
            "type": "Element",
        }
    )
    method: None | str = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class PointConstraint:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    is_enforced: bool = field(
        metadata={
            "name": "isEnforced",
            "type": "Element",
        }
    )
    socket_body_1: str = field(
        metadata={
            "type": "Element",
        }
    )
    socket_body_2: str = field(
        metadata={
            "type": "Element",
        }
    )
    location_body_1: str = field(
        metadata={
            "type": "Element",
        }
    )
    location_body_2: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class SimmSpline:
    name: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    x: str = field(
        metadata={
            "type": "Element",
        }
    )
    y: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class SurfaceProperties:
    representation: int = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class TendonForceLengthCurve:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    value: str = field(default="")


@dataclass(kw_only=True)
class Umberger2010MuscleMetabolicsProbeMetabolicMuscleParameter:
    class Meta:
        name = "Umberger2010MuscleMetabolicsProbe_MetabolicMuscleParameter"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    ratio_slow_twitch_fibers: float = field(
        metadata={
            "type": "Element",
        }
    )
    use_provided_muscle_mass: bool = field(
        metadata={
            "type": "Element",
        }
    )
    provided_muscle_mass: Decimal | float = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Appearance:
    visible: None | bool = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    opacity: None | float | Decimal | int = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    color: str = field(
        metadata={
            "type": "Element",
        }
    )
    surface_properties: None | SurfaceProperties = field(
        default=None,
        metadata={
            "name": "SurfaceProperties",
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class ModelVisualPreferences:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    model_display_hints: ModelDisplayHints = field(
        metadata={
            "name": "ModelDisplayHints",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class PhysicalOffsetFrame:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    components: None | Components = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    frame_geometry: FrameGeometry = field(
        metadata={
            "name": "FrameGeometry",
            "type": "Element",
        }
    )
    attached_geometry: None | AttachedGeometry = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    socket_parent: str = field(
        metadata={
            "type": "Element",
        }
    )
    translation: None | str = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    orientation: None | str = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class TransformAxis:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    coordinates: None | str = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    axis: str = field(
        metadata={
            "type": "Element",
        }
    )
    constant: None | Constant = field(
        default=None,
        metadata={
            "name": "Constant",
            "type": "Element",
        },
    )
    simm_spline: None | SimmSpline = field(
        default=None,
        metadata={
            "name": "SimmSpline",
            "type": "Element",
        },
    )
    linear_function: None | LinearFunction = field(
        default=None,
        metadata={
            "name": "LinearFunction",
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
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


@dataclass(kw_only=True)
class CoupledCoordinatesFunction:
    class Meta:
        name = "coupled_coordinates_function"

    linear_function: LinearFunction = field(
        metadata={
            "name": "LinearFunction",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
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


@dataclass(kw_only=True)
class XLocation:
    class Meta:
        name = "x_location"

    simm_spline: SimmSpline = field(
        metadata={
            "name": "SimmSpline",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class YLocation:
    class Meta:
        name = "y_location"

    simm_spline: SimmSpline = field(
        metadata={
            "name": "SimmSpline",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class ZLocation:
    class Meta:
        name = "z_location"

    simm_spline: SimmSpline = field(
        metadata={
            "name": "SimmSpline",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Brick:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    scale_factors: str = field(
        metadata={
            "type": "Element",
        }
    )
    appearance: Appearance = field(
        metadata={
            "name": "Appearance",
            "type": "Element",
        }
    )
    half_lengths: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class ContactCylinder:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    orientation: str = field(
        metadata={
            "type": "Element",
        }
    )
    appearance: Appearance = field(
        metadata={
            "name": "Appearance",
            "type": "Element",
        }
    )
    radius: float = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class CoordinateCouplerConstraint:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    is_enforced: bool = field(
        metadata={
            "name": "isEnforced",
            "type": "Element",
        }
    )
    coupled_coordinates_function: CoupledCoordinatesFunction = field(
        metadata={
            "type": "Element",
        }
    )
    independent_coordinate_names: str = field(
        metadata={
            "type": "Element",
        }
    )
    dependent_coordinate_name: str = field(
        metadata={
            "type": "Element",
        }
    )
    scale_factor: int = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Mesh:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    scale_factors: str = field(
        metadata={
            "type": "Element",
        }
    )
    appearance: Appearance = field(
        metadata={
            "name": "Appearance",
            "type": "Element",
        }
    )
    mesh_file: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class MovingPathPoint:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_parent_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    socket_x_coordinate: str = field(
        metadata={
            "type": "Element",
        }
    )
    socket_y_coordinate: str = field(
        metadata={
            "type": "Element",
        }
    )
    socket_z_coordinate: str = field(
        metadata={
            "type": "Element",
        }
    )
    x_location: XLocation = field(
        metadata={
            "type": "Element",
        }
    )
    y_location: YLocation = field(
        metadata={
            "type": "Element",
        }
    )
    z_location: ZLocation = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class SpatialTransform:
    transform_axis: list[TransformAxis] = field(
        default_factory=list,
        metadata={
            "name": "TransformAxis",
            "type": "Element",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class Sphere:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    scale_factors: None | str = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    appearance: Appearance = field(
        metadata={
            "name": "Appearance",
            "type": "Element",
        }
    )
    radius: float = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class WrapCylinder:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    active: bool = field(
        metadata={
            "type": "Element",
        }
    )
    xyz_body_rotation: str = field(
        metadata={
            "type": "Element",
        }
    )
    translation: str = field(
        metadata={
            "type": "Element",
        }
    )
    quadrant: str = field(
        metadata={
            "type": "Element",
        }
    )
    appearance: Appearance = field(
        metadata={
            "name": "Appearance",
            "type": "Element",
        }
    )
    radius: Decimal | float = field(
        metadata={
            "type": "Element",
        }
    )
    length: Decimal | float = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class WrapEllipsoid:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    active: bool = field(
        metadata={
            "type": "Element",
        }
    )
    xyz_body_rotation: str = field(
        metadata={
            "type": "Element",
        }
    )
    translation: str = field(
        metadata={
            "type": "Element",
        }
    )
    quadrant: str = field(
        metadata={
            "type": "Element",
        }
    )
    appearance: None | Appearance = field(
        default=None,
        metadata={
            "name": "Appearance",
            "type": "Element",
        },
    )
    dimensions: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class WrapSphere:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    active: bool = field(
        metadata={
            "type": "Element",
        }
    )
    xyz_body_rotation: str = field(
        metadata={
            "type": "Element",
        }
    )
    translation: str = field(
        metadata={
            "type": "Element",
        }
    )
    quadrant: str = field(
        metadata={
            "type": "Element",
        }
    )
    appearance: Appearance = field(
        metadata={
            "name": "Appearance",
            "type": "Element",
        }
    )
    radius: Decimal = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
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


@dataclass(kw_only=True)
class BallJoint:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_parent_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    socket_child_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    coordinates: Coordinates = field(
        metadata={
            "type": "Element",
        }
    )
    frames: Frames = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class CustomJoint:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_parent_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    socket_child_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    coordinates: Coordinates = field(
        metadata={
            "type": "Element",
        }
    )
    frames: Frames = field(
        metadata={
            "type": "Element",
        }
    )
    spatial_transform: SpatialTransform = field(
        metadata={
            "name": "SpatialTransform",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class ScapulothoracicJoint:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_parent_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    socket_child_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    coordinates: Coordinates = field(
        metadata={
            "type": "Element",
        }
    )
    frames: Frames = field(
        metadata={
            "type": "Element",
        }
    )
    thoracic_ellipsoid_radii_x_y_z: str = field(
        metadata={
            "type": "Element",
        }
    )
    scapula_winging_axis_origin: str = field(
        metadata={
            "type": "Element",
        }
    )
    scapula_winging_axis_direction: int = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class WeldConstraint:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    is_enforced: bool = field(
        metadata={
            "name": "isEnforced",
            "type": "Element",
        }
    )
    socket_frame1: str = field(
        metadata={
            "type": "Element",
        }
    )
    socket_frame2: str = field(
        metadata={
            "type": "Element",
        }
    )
    frames: Frames = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class WeldJoint:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    socket_parent_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    socket_child_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    frames: Frames = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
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
    contact_cylinder: None | ContactCylinder = field(
        default=None,
        metadata={
            "name": "ContactCylinder",
            "type": "Element",
        },
    )
    imu: None | Imu = field(
        default=None,
        metadata={
            "name": "IMU",
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class Cylinder:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    components: None | Components = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    socket_frame: str = field(
        metadata={
            "type": "Element",
        }
    )
    scale_factors: None | str = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    appearance: Appearance = field(
        metadata={
            "name": "Appearance",
            "type": "Element",
        }
    )
    radius: float = field(
        metadata={
            "type": "Element",
        }
    )
    half_height: float | Decimal = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Objects:
    class Meta:
        name = "objects"

    custom_joint: list[CustomJoint] = field(
        default_factory=list,
        metadata={
            "name": "CustomJoint",
            "type": "Element",
            "sequence": 1,
        },
    )
    scapulothoracic_joint: list[ScapulothoracicJoint] = field(
        default_factory=list,
        metadata={
            "name": "ScapulothoracicJoint",
            "type": "Element",
            "sequence": 1,
        },
    )
    weld_joint: list[WeldJoint] = field(
        default_factory=list,
        metadata={
            "name": "WeldJoint",
            "type": "Element",
        },
    )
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
    moving_path_point: None | MovingPathPoint = field(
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
    body: list[Body] = field(
        default_factory=list,
        metadata={
            "name": "Body",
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
    coordinate_limit_force: list[CoordinateLimitForce] = field(
        default_factory=list,
        metadata={
            "name": "CoordinateLimitForce",
            "type": "Element",
        },
    )
    point_constraint: list[PointConstraint] = field(
        default_factory=list,
        metadata={
            "name": "PointConstraint",
            "type": "Element",
        },
    )
    wrap_ellipsoid: None | WrapEllipsoid = field(
        default=None,
        metadata={
            "name": "WrapEllipsoid",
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
    umberger2010_muscle_metabolics_probe: (
        None | Umberger2010MuscleMetabolicsProbe
    ) = field(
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
    schutte1993_muscle_deprecated: list[Schutte1993MuscleDeprecated] = field(
        default_factory=list,
        metadata={
            "name": "Schutte1993Muscle_Deprecated",
            "type": "Element",
        },
    )
    millard2012_equilibrium_muscle: list[Millard2012EquilibriumMuscle] = field(
        default_factory=list,
        metadata={
            "name": "Millard2012EquilibriumMuscle",
            "type": "Element",
        },
    )
    thelen2003_muscle: list[Thelen2003Muscle] = field(
        default_factory=list,
        metadata={
            "name": "Thelen2003Muscle",
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class BodySet:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    objects: Objects = field(
        metadata={
            "type": "Element",
        }
    )
    groups: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class ConstraintSet:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    objects: Objects = field(
        metadata={
            "type": "Element",
        }
    )
    groups: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class ForceSet:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    objects: Objects = field(
        metadata={
            "type": "Element",
        }
    )
    groups: Groups = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class JointSet:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    objects: Objects = field(
        metadata={
            "type": "Element",
        }
    )
    groups: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class MarkerSet:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    objects: Objects = field(
        metadata={
            "type": "Element",
        }
    )
    groups: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class PathPointSet:
    objects: Objects = field(
        metadata={
            "type": "Element",
        }
    )
    groups: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class PathWrapSet:
    objects: Objects = field(
        metadata={
            "type": "Element",
        }
    )
    groups: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class ProbeSet:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    objects: Objects = field(
        metadata={
            "type": "Element",
        }
    )
    groups: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class Umberger2010MuscleMetabolicsProbeMetabolicMuscleParameterSet:
    class Meta:
        name = "Umberger2010MuscleMetabolicsProbe_MetabolicMuscleParameterSet"

    objects: Objects = field(
        metadata={
            "type": "Element",
        }
    )
    groups: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class WrapObjectSet:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    objects: Objects = field(
        metadata={
            "type": "Element",
        }
    )
    groups: None | object = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class AttachedGeometry:
    class Meta:
        name = "attached_geometry"

    brick: None | Brick = field(
        default=None,
        metadata={
            "name": "Brick",
            "type": "Element",
        },
    )
    sphere: None | Sphere = field(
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
    cylinder: None | Cylinder = field(
        default=None,
        metadata={
            "name": "Cylinder",
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class Body:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    components: None | Components = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    frame_geometry: FrameGeometry = field(
        metadata={
            "name": "FrameGeometry",
            "type": "Element",
        }
    )
    attached_geometry: None | AttachedGeometry = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    wrap_object_set: None | WrapObjectSet = field(
        default=None,
        metadata={
            "name": "WrapObjectSet",
            "type": "Element",
        },
    )
    mass: int | float | Decimal | str = field(
        metadata={
            "type": "Element",
        }
    )
    mass_center: None | str = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    inertia: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class GeometryPath:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    appearance: Appearance = field(
        metadata={
            "name": "Appearance",
            "type": "Element",
        }
    )
    path_point_set: PathPointSet = field(
        metadata={
            "name": "PathPointSet",
            "type": "Element",
        }
    )
    path_wrap_set: None | PathWrapSet = field(
        default=None,
        metadata={
            "name": "PathWrapSet",
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class Ground:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    frame_geometry: FrameGeometry = field(
        metadata={
            "name": "FrameGeometry",
            "type": "Element",
        }
    )
    attached_geometry: None | AttachedGeometry = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    wrap_object_set: None | WrapObjectSet = field(
        default=None,
        metadata={
            "name": "WrapObjectSet",
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class Umberger2010MuscleMetabolicsProbe:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    enabled: bool = field(
        metadata={
            "type": "Element",
        }
    )
    probe_operation: str = field(
        metadata={
            "type": "Element",
        }
    )
    initial_conditions_for_integration: int = field(
        metadata={
            "type": "Element",
        }
    )
    activation_maintenance_rate_on: bool = field(
        metadata={
            "type": "Element",
        }
    )
    shortening_rate_on: bool = field(
        metadata={
            "type": "Element",
        }
    )
    basal_rate_on: bool = field(
        metadata={
            "type": "Element",
        }
    )
    mechanical_work_rate_on: bool = field(
        metadata={
            "type": "Element",
        }
    )
    aerobic_factor: float = field(
        metadata={
            "type": "Element",
        }
    )
    report_total_metabolics_only: bool = field(
        metadata={
            "type": "Element",
        }
    )
    umberger2010_muscle_metabolics_probe_metabolic_muscle_parameter_set: Umberger2010MuscleMetabolicsProbeMetabolicMuscleParameterSet = field(
        metadata={
            "name": "Umberger2010MuscleMetabolicsProbe_MetabolicMuscleParameterSet",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Millard2012EquilibriumMuscle:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    applies_force: bool = field(
        metadata={
            "name": "appliesForce",
            "type": "Element",
        }
    )
    geometry_path: GeometryPath = field(
        metadata={
            "name": "GeometryPath",
            "type": "Element",
        }
    )
    optimal_force: int = field(
        metadata={
            "type": "Element",
        }
    )
    max_isometric_force: int = field(
        metadata={
            "type": "Element",
        }
    )
    optimal_fiber_length: float | Decimal = field(
        metadata={
            "type": "Element",
        }
    )
    tendon_slack_length: Decimal | float = field(
        metadata={
            "type": "Element",
        }
    )
    pennation_angle_at_optimal: int | float | Decimal = field(
        metadata={
            "type": "Element",
        }
    )
    max_contraction_velocity: int = field(
        metadata={
            "type": "Element",
        }
    )
    active_force_length_curve: ActiveForceLengthCurve = field(
        metadata={
            "name": "ActiveForceLengthCurve",
            "type": "Element",
        }
    )
    force_velocity_curve: ForceVelocityCurve = field(
        metadata={
            "name": "ForceVelocityCurve",
            "type": "Element",
        }
    )
    fiber_force_length_curve: FiberForceLengthCurve = field(
        metadata={
            "name": "FiberForceLengthCurve",
            "type": "Element",
        }
    )
    tendon_force_length_curve: TendonForceLengthCurve = field(
        metadata={
            "name": "TendonForceLengthCurve",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Schutte1993MuscleDeprecated:
    class Meta:
        name = "Schutte1993Muscle_Deprecated"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    geometry_path: GeometryPath = field(
        metadata={
            "name": "GeometryPath",
            "type": "Element",
        }
    )
    max_isometric_force: int = field(
        metadata={
            "type": "Element",
        }
    )
    optimal_fiber_length: Decimal | float = field(
        metadata={
            "type": "Element",
        }
    )
    tendon_slack_length: float | Decimal = field(
        metadata={
            "type": "Element",
        }
    )
    pennation_angle_at_optimal: float | Decimal | int = field(
        metadata={
            "type": "Element",
        }
    )
    activation1: Decimal | float = field(
        metadata={
            "type": "Element",
        }
    )
    activation2: Decimal | float = field(
        metadata={
            "type": "Element",
        }
    )
    simm_spline: SimmSpline = field(
        metadata={
            "name": "SimmSpline",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Thelen2003Muscle:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    applies_force: bool = field(
        metadata={
            "name": "appliesForce",
            "type": "Element",
        }
    )
    min_control: None | float = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    geometry_path: GeometryPath = field(
        metadata={
            "name": "GeometryPath",
            "type": "Element",
        }
    )
    optimal_force: None | int = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    max_isometric_force: int | float = field(
        metadata={
            "type": "Element",
        }
    )
    optimal_fiber_length: float | Decimal | int = field(
        metadata={
            "type": "Element",
        }
    )
    tendon_slack_length: Decimal | float | int = field(
        metadata={
            "type": "Element",
        }
    )
    pennation_angle_at_optimal: int | float | Decimal = field(
        metadata={
            "type": "Element",
        }
    )
    max_contraction_velocity: None | int = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    fmax_tendon_strain: Decimal = field(
        metadata={
            "name": "FmaxTendonStrain",
            "type": "Element",
        }
    )
    fmax_muscle_strain: Decimal = field(
        metadata={
            "name": "FmaxMuscleStrain",
            "type": "Element",
        }
    )
    kshape_active: float = field(
        metadata={
            "name": "KshapeActive",
            "type": "Element",
        }
    )
    kshape_passive: int = field(
        metadata={
            "name": "KshapePassive",
            "type": "Element",
        }
    )
    af: Decimal = field(
        metadata={
            "name": "Af",
            "type": "Element",
        }
    )
    flen: float = field(
        metadata={
            "name": "Flen",
            "type": "Element",
        }
    )
    activation_time_constant: float = field(
        metadata={
            "type": "Element",
        }
    )
    deactivation_time_constant: Decimal = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Defaults:
    class Meta:
        name = "defaults"

    thelen2003_muscle: Thelen2003Muscle = field(
        metadata={
            "name": "Thelen2003Muscle",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Model:
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    defaults: None | Defaults = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    ground: None | Ground = field(
        default=None,
        metadata={
            "name": "Ground",
            "type": "Element",
        },
    )
    gravity: None | str = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    credits: None | str = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    publications: None | str = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    length_units: None | str = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    force_units: None | str = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    body_set: BodySet = field(
        metadata={
            "name": "BodySet",
            "type": "Element",
        }
    )
    joint_set: JointSet = field(
        metadata={
            "name": "JointSet",
            "type": "Element",
        }
    )
    controller_set: None | ControllerSet = field(
        default=None,
        metadata={
            "name": "ControllerSet",
            "type": "Element",
        },
    )
    constraint_set: None | ConstraintSet = field(
        default=None,
        metadata={
            "name": "ConstraintSet",
            "type": "Element",
        },
    )
    force_set: None | ForceSet = field(
        default=None,
        metadata={
            "name": "ForceSet",
            "type": "Element",
        },
    )
    marker_set: None | MarkerSet = field(
        default=None,
        metadata={
            "name": "MarkerSet",
            "type": "Element",
        },
    )
    contact_geometry_set: None | ContactGeometrySet = field(
        default=None,
        metadata={
            "name": "ContactGeometrySet",
            "type": "Element",
        },
    )
    probe_set: None | ProbeSet = field(
        default=None,
        metadata={
            "name": "ProbeSet",
            "type": "Element",
        },
    )
    component_set: None | ComponentSet = field(
        default=None,
        metadata={
            "name": "ComponentSet",
            "type": "Element",
        },
    )
    model_visual_preferences: None | ModelVisualPreferences = field(
        default=None,
        metadata={
            "name": "ModelVisualPreferences",
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class OpenSimDocument:
    version: int = field(
        metadata={
            "name": "Version",
            "type": "Attribute",
        }
    )
    model: Model = field(
        metadata={
            "name": "Model",
            "type": "Element",
        }
    )
