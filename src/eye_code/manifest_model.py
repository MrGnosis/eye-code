from pydantic import BaseModel, Field, root_validator
from typing import Dict, Literal, Union

class BaseMeta(BaseModel):
    """
    Base metadata entry for all compressed files.
    Every plugin produces a dict that fits this schema.
    """
    type: Literal[
        "text", "text-ai", "image", "audio",
        "binary", "zpaq", "pipeline"
    ]
    encoding: str
    data: str  # hex-encoded compressed blob


class AudioMeta(BaseMeta):
    """
    Audio metadata includes a sample rate.
    """
    type: Literal["audio"]
    sr: int


ManifestEntry = Union[BaseMeta, AudioMeta]


class Manifest(BaseModel):
    """
    Full EYE-CODE manifest document.
    """
    schema_version: int = Field(..., const=True)
    __root__: Dict[str, ManifestEntry]

    @root_validator(pre=True)
    def ensure_schema_version(cls, values):
        if "schema_version" not in values:
            return {"schema_version": 1, **values}
        return values
