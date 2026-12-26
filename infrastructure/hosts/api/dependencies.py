from pathlib import Path

from lagom import Container

from apps.channels.adapters.mode_catalog import YamlModeCatalog
from apps.channels.adapters.sql.channel_repository import SqlChannelRepository
from apps.channels.adapters.sql.draft_repository import SqlDraftRepository
from apps.channels.domain.ports import ChannelRepository, DraftRepository, ModeCatalog
from apps.libs.database.session import SessionFactory
from apps.libs.transaction import Transaction


def build_container(sessions: SessionFactory) -> Container:
    container = Container()
    # Lagom uses abstract classes as keys and only constructs the concrete bindings.
    container[Transaction] = sessions  # type: ignore[type-abstract]
    container[SessionFactory] = sessions
    container[ChannelRepository] = SqlChannelRepository  # type: ignore[type-abstract]
    container[DraftRepository] = SqlDraftRepository  # type: ignore[type-abstract]
    modes = Path(__file__).resolve().parents[3] / "apps/workflows/modes.yaml"
    container[ModeCatalog] = YamlModeCatalog(modes)  # type: ignore[type-abstract]
    return container
