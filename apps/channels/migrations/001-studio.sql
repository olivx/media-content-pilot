--liquibase formatted sql
--changeset media-pilot:channels-001
CREATE SCHEMA channels;

CREATE TABLE channels.profile (
    id UUID PRIMARY KEY,
    name VARCHAR(120) NOT NULL CHECK (btrim(name) <> ''),
    audience VARCHAR(300) NOT NULL CHECK (btrim(audience) <> ''),
    language VARCHAR(80) NOT NULL CHECK (btrim(language) <> ''),
    format VARCHAR(120) NOT NULL CHECK (btrim(format) <> ''),
    min_minutes INTEGER NOT NULL,
    max_minutes INTEGER NOT NULL,
    voice VARCHAR(200) NOT NULL,
    "references" VARCHAR(4000) NOT NULL,
    version INTEGER NOT NULL CHECK (version > 0),
    CHECK (min_minutes >= 1 AND min_minutes <= max_minutes AND max_minutes <= 1440)
);

CREATE TABLE channels.draft (
    id UUID PRIMARY KEY,
    channel_id UUID NOT NULL REFERENCES channels.profile(id),
    title VARCHAR(180) NOT NULL CHECK (btrim(title) <> ''),
    idea VARCHAR(8000) NOT NULL,
    version INTEGER NOT NULL CHECK (version > 0)
);
CREATE INDEX draft_channel_title_idx ON channels.draft (channel_id, title, id);

--rollback DROP TABLE channels.draft;
--rollback DROP TABLE channels.profile;
--rollback DROP SCHEMA channels;
