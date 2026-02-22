from pydantic import BaseModel


class RenameSimple(BaseModel):
    source: str
    dest: str
    fix_com: bool | None = False
    default_value: str | None = None
    range: str | None = None
    translation: str | None = None
    frame_name: str | None = None
    sided: bool | None = True


class RenameJoint(BaseModel):
    source: str
    dest: str
    coordinates: list[RenameSimple]
    frame_name: str | None = None
    translation: str | None = None
    orientation: str | None = None


class GeometryConfiguration(BaseModel):
    files: list[RenameSimple]
    input_dir: str
    output_dir: str


class OsimModelConfiguration(BaseModel):
    model: RenameSimple
    bodies: list[RenameSimple]
    joints: list[RenameJoint]
    clear_forces: bool = False
    clear_probes: bool = False
    input_dir: str
    output_dir: str


class Configuration(BaseModel):
    geometry_config: GeometryConfiguration
    osim_model_config: OsimModelConfiguration
