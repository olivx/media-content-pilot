from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from apps.channels.domain.entities import (
    DraftContent,
    MediaType,
    ProductionProfile,
    Profile,
    VideoSettings,
)


class DTO(BaseModel):
    model_config = ConfigDict(
        extra="forbid", str_strip_whitespace=True, strict=True, from_attributes=True
    )


class VideoSettingsDTO(DTO):
    min_seconds: int
    max_seconds: int
    voice: str = ""


class ModeDTO(DTO):
    id: str
    name: str
    media_type: MediaType
    workflow: str
    format: str
    video: VideoSettingsDTO | None


class ProductionProfileDTO(DTO):
    mode: str
    format: str
    video: VideoSettingsDTO | None = None

    def to_production_profile(self) -> ProductionProfile:
        return ProductionProfile(
            mode=self.mode,
            format=self.format,
            video=VideoSettings(**self.video.model_dump()) if self.video else None,
        )


class ProfileDTO(DTO):
    name: str
    audience: str
    language: str
    channel_type: str = ""
    references: str = ""
    preferred_platform: str = ""
    production_profile: ProductionProfileDTO | None = None

    def to_profile(self) -> Profile:
        production = self.production_profile
        return Profile(
            name=self.name,
            audience=self.audience,
            language=self.language,
            channel_type=self.channel_type,
            references=self.references,
            preferred_platform=self.preferred_platform,
            production_profile=production.to_production_profile() if production else None,
        )


class EditChannelDTO(ProfileDTO):
    version: int = Field(ge=1)


class ChannelDTO(EditChannelDTO):
    id: UUID


class DraftContentDTO(DTO):
    title: str
    idea: str = ""

    def to_content(self) -> DraftContent:
        return DraftContent(title=self.title, idea=self.idea)


class EditDraftDTO(DraftContentDTO):
    version: int = Field(ge=1)


class DraftDTO(EditDraftDTO):
    id: UUID
    channel_id: UUID
