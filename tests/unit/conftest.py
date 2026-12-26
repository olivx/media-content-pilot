import pytest

from apps.channels.domain.entities import ProductionProfile, Profile, VideoSettings
from apps.channels.domain.ports import ChannelRepository
from apps.channels.domain.use_cases.channels import ChannelUseCases
from apps.channels.domain.use_cases.drafts import DraftUseCases

from .fakes import CountCommits, InMemoryChannelRepository, InMemoryDraftRepository, SampleModes


@pytest.fixture
def transaction() -> CountCommits:
    return CountCommits()


@pytest.fixture
def repository() -> ChannelRepository:
    return InMemoryChannelRepository()


@pytest.fixture
def channels(repository: ChannelRepository, transaction: CountCommits) -> ChannelUseCases:
    return ChannelUseCases(repository, transaction, SampleModes())


@pytest.fixture
def drafts(repository: ChannelRepository, transaction: CountCommits) -> DraftUseCases:
    return DraftUseCases(repository, InMemoryDraftRepository(), transaction)


@pytest.fixture
def profile() -> Profile:
    return Profile(
        name="Travel",
        audience="Hikers",
        language="en",
        references="Field notes",
    )


@pytest.fixture
def production() -> ProductionProfile:
    return ProductionProfile(
        mode="clip@1",
        format="Narrated",
        video=VideoSettings(min_seconds=15, max_seconds=45, voice="Warm"),
    )
