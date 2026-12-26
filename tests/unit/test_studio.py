from dataclasses import replace
from uuid import uuid4

import pytest

from apps.channels.domain.entities import DraftContent, ProductionProfile, Profile, VideoSettings
from apps.channels.domain.errors import NotFound, StaleVersion, ValidationError
from apps.channels.domain.use_cases.channels import ChannelUseCases
from apps.channels.domain.use_cases.drafts import DraftUseCases

from .fakes import CountCommits


@pytest.mark.parametrize(("minimum", "maximum"), [(0, 1), (9, 8), (1, 86401)])
def test_invalid_range_is_rejected_before_writing(
    production: ProductionProfile,
    minimum: int,
    maximum: int,
    profile: Profile,
    channels: ChannelUseCases,
    transaction: CountCommits,
) -> None:
    video = VideoSettings(min_seconds=minimum, max_seconds=maximum)
    invalid = replace(profile, production_profile=replace(production, video=video))
    with pytest.raises(ValidationError):
        channels.create_channel(invalid)
    original = channels.create_channel(profile)
    with pytest.raises(ValidationError):
        channels.edit_channel(original.id, original.version, invalid)
    assert channels.list_channels() == [original]
    assert transaction.count == 1


def test_equal_duration_is_valid(
    channels: ChannelUseCases, profile: Profile, production: ProductionProfile
) -> None:
    video = VideoSettings(min_seconds=12, max_seconds=12)
    settings = replace(production, video=video)
    channel = channels.create_channel(replace(profile, production_profile=settings))
    assert channel.production_profile == settings


def test_mode_controls_media_settings(
    channels: ChannelUseCases, profile: Profile, production: ProductionProfile
) -> None:
    for invalid in (
        replace(production, mode="clip@2"),
        replace(production, video=None),
        replace(production, mode="book@1"),
    ):
        with pytest.raises(ValidationError):
            channels.create_channel(replace(profile, production_profile=invalid))
    assert channels.list_channels() == []


@pytest.mark.parametrize("name", [" ", "x" * 121, "a\x00b"])
def test_invalid_name(channels: ChannelUseCases, profile: Profile, name: str) -> None:
    with pytest.raises(ValidationError):
        channels.create_channel(replace(profile, name=name))
    assert channels.list_channels() == []


def test_invalid_draft_cannot_be_created_or_saved(
    channels: ChannelUseCases, drafts: DraftUseCases, profile: Profile
) -> None:
    channel = channels.create_channel(profile)
    invalid = DraftContent(title=" ")
    with pytest.raises(ValidationError):
        drafts.create_draft(channel.id, invalid)
    draft = drafts.create_draft(channel.id, DraftContent(title="A story"))
    with pytest.raises(ValidationError):
        drafts.edit_draft(channel.id, draft.id, draft.version, invalid)
    assert drafts.list_drafts(channel.id) == [draft]


def test_independent_channels_and_no_commits_on_reads_or_failures(
    channels: ChannelUseCases, drafts: DraftUseCases, profile: Profile, transaction: CountCommits
) -> None:
    first = channels.create_channel(profile)
    second = channels.create_channel(replace(profile, name="Food"))
    content = DraftContent(title="One trail", idea="Travel by foot")
    draft = drafts.create_draft(first.id, content)
    assert drafts.list_drafts(first.id) == [draft]
    assert drafts.list_drafts(second.id) == []
    with pytest.raises(NotFound):
        drafts.create_draft(uuid4(), content)
    updated = drafts.edit_draft(first.id, draft.id, draft.version, content)
    with pytest.raises(StaleVersion):
        drafts.edit_draft(first.id, draft.id, draft.version, content)
    assert transaction.count == 4
    assert drafts.list_drafts(first.id) == [updated]
