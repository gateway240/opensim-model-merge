from pydantic import BaseModel


class FileRename(BaseModel):
    source: str
    dest: str


class GeometryConfiguration(BaseModel):
    files: list[FileRename]
    input_dir: str
    output_dir: str


class Configuration(BaseModel):
    geometry_config: GeometryConfiguration
