from sqlalchemy import Column, ForeignKey, Index, Integer, MetaData, String, Table, Uuid

metadata = MetaData(schema="channels")
profiles = Table(
    "profile",
    metadata,
    Column("id", Uuid, primary_key=True),
    Column("name", String(120), nullable=False),
    Column("audience", String(300), nullable=False),
    Column("language", String(80), nullable=False),
    Column("channel_type", String(80), nullable=False, server_default=""),
    Column("preferred_platform", String(80), nullable=False, server_default=""),
    Column("references", String(4000), nullable=False, quote=True),
    Column("version", Integer, nullable=False),
)
production_profiles = Table(
    "production_profile",
    metadata,
    Column(
        "channel_id", Uuid, ForeignKey("channels.profile.id", ondelete="CASCADE"), primary_key=True
    ),
    Column("mode", String(120), nullable=False),
    Column("format", String(120), nullable=False),
)
video_settings = Table(
    "video_settings",
    metadata,
    Column(
        "channel_id",
        Uuid,
        ForeignKey("channels.production_profile.channel_id", ondelete="CASCADE"),
        primary_key=True,
    ),
    Column("min_seconds", Integer, nullable=False),
    Column("max_seconds", Integer, nullable=False),
    Column("voice", String(200), nullable=False),
)
drafts = Table(
    "draft",
    metadata,
    Column("id", Uuid, primary_key=True),
    Column("channel_id", Uuid, ForeignKey("channels.profile.id"), nullable=False),
    Column("title", String(180), nullable=False),
    Column("idea", String(8000), nullable=False),
    Column("version", Integer, nullable=False),
)

Index("draft_channel_title_idx", drafts.c.channel_id, drafts.c.title, drafts.c.id)
