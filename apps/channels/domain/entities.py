from dataclasses import dataclass
from typing import Literal
from uuid import UUID

MediaType = Literal["video", "document"]


@dataclass(kw_only=True)
class VideoSettings:
    min_seconds: int
    max_seconds: int
    voice: str = ""


@dataclass(kw_only=True)
class Mode:
    id: str
    name: str
    media_type: MediaType
    workflow: str
    format: str
    video: VideoSettings | None = None


@dataclass(kw_only=True)
class ProductionProfile:
    mode: str
    format: str
    video: VideoSettings | None = None


@dataclass(kw_only=True)
class Profile:
    name: str
    audience: str
    language: str
    channel_type: str = ""
    references: str = ""
    preferred_platform: str = ""
    production_profile: ProductionProfile | None = None


@dataclass(kw_only=True)
class Channel(Profile):
    id: UUID
    version: int


@dataclass(kw_only=True)
class DraftContent:
    title: str
    idea: str = ""


@dataclass(kw_only=True)
class Draft(DraftContent):
    id: UUID
    channel_id: UUID
    version: int
