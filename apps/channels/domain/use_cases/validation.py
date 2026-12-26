from ..entities import DraftContent, MediaType, Profile, VideoSettings
from ..errors import ValidationError
from ..ports import ModeCatalog


def validate_text(value: str, field: str, limit: int, *, required: bool = True) -> None:
    if required and not value.strip():
        raise ValidationError(f"{field} is required.")
    if len(value) > limit or "\x00" in value:
        raise ValidationError(f"{field} must be valid text of at most {limit} characters.")


def validate_settings(media_type: MediaType, format_name: str, video: VideoSettings | None) -> None:
    validate_text(format_name, "Format", 120)
    if media_type != "video":
        if video is not None:
            raise ValidationError("Only video modes accept video settings.")
        return
    if video is None:
        raise ValidationError("Video modes require a duration range.")
    validate_text(video.voice, "Voice", 200, required=False)
    if not 1 <= video.min_seconds <= video.max_seconds <= 86400:
        raise ValidationError("Use 1–86400 seconds with the minimum at or below the maximum.")


def validate_profile(profile: Profile, modes: ModeCatalog) -> None:
    validate_text(profile.name, "Channel name", 120)
    validate_text(profile.audience, "Audience", 300)
    validate_text(profile.language, "Language", 80)
    validate_text(profile.channel_type, "Channel type", 80, required=False)
    validate_text(profile.preferred_platform, "Preferred platform", 80, required=False)
    validate_text(profile.references, "References", 4000, required=False)
    production = profile.production_profile
    if production is None:
        return
    mode = next((item for item in modes.list_modes() if item.id == production.mode), None)
    if mode is None:
        raise ValidationError("Select an available production mode.")
    validate_settings(mode.media_type, production.format, production.video)


def validate_draft(content: DraftContent) -> None:
    validate_text(content.title, "Working title", 180)
    validate_text(content.idea, "Idea", 8000, required=False)
