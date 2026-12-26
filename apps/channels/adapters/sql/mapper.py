from functools import cache

from sqlalchemy.orm import registry, relationship

from ...domain.entities import Channel, Draft, ProductionProfile, VideoSettings
from .schema import drafts, metadata, production_profiles, profiles, video_settings

mapper_registry = registry(metadata=metadata)


@cache
def init_mappers() -> None:
    mapper_registry.map_imperatively(VideoSettings, video_settings)
    mapper_registry.map_imperatively(
        ProductionProfile,
        production_profiles,
        properties={
            "video": relationship(
                VideoSettings, uselist=False, lazy="joined", cascade="all, delete-orphan"
            )
        },
    )
    mapper_registry.map_imperatively(
        Channel,
        profiles,
        properties={
            "production_profile": relationship(
                ProductionProfile, uselist=False, lazy="joined", cascade="all, delete-orphan"
            )
        },
    )
    mapper_registry.map_imperatively(Draft, drafts)
