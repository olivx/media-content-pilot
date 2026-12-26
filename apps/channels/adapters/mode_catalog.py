from pathlib import Path
from typing import Annotated

import yaml
from pydantic import BaseModel, ConfigDict, Field, TypeAdapter

from ..domain.entities import MediaType, Mode, VideoSettings
from ..domain.ports import ModeCatalog
from ..domain.use_cases.validation import validate_settings, validate_text

Revision = Annotated[str, Field(pattern=r"^[a-z][a-z0-9-]*@[1-9][0-9]*$", max_length=120)]


class VideoDefaults(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    min_seconds: int
    max_seconds: int
    voice: str = ""


class ModeDefinition(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    id: Revision
    name: str
    media_type: MediaType
    workflow: Revision
    format: str
    video: VideoDefaults | None = None

    def to_mode(self) -> Mode:
        video = VideoSettings(**self.video.model_dump()) if self.video else None
        validate_text(self.name, "Mode name", 120)
        validate_settings(self.media_type, self.format, video)
        return Mode(**self.model_dump(exclude={"video"}), video=video)


class YamlModeCatalog(ModeCatalog):
    def __init__(self, path: Path) -> None:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        definitions = TypeAdapter(list[ModeDefinition]).validate_python(data)
        self._modes = [definition.to_mode() for definition in definitions]
        if len({mode.id for mode in self._modes}) != len(self._modes):
            raise ValueError("Duplicate production mode revision.")

    def list_modes(self) -> list[Mode]:
        return list(self._modes)
