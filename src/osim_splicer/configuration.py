from pydantic import BaseModel


class RenameSimple(BaseModel):
    source: str
    dest: str


class RenameJoint(BaseModel):
    source: str
    dest: str
    coordinates: list[RenameSimple]


class GeometryConfiguration(BaseModel):
    files: list[RenameSimple]
    input_dir: str
    output_dir: str


class OsimModelConfiguration(BaseModel):
    model: RenameSimple
    bodies: list[RenameSimple]
    joints: list[RenameJoint]
    input_dir: str
    output_dir: str


class Configuration(BaseModel):
    geometry_config: GeometryConfiguration
    osim_model_config: OsimModelConfiguration
