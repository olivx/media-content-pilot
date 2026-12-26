--liquibase formatted sql
--changeset media-pilot:channels-002
ALTER TABLE channels.profile
    ADD COLUMN channel_type VARCHAR(80) NOT NULL DEFAULT '',
    ADD COLUMN preferred_platform VARCHAR(80) NOT NULL DEFAULT '';

CREATE TABLE channels.production_profile (
    channel_id UUID PRIMARY KEY REFERENCES channels.profile(id) ON DELETE CASCADE,
    mode VARCHAR(120) NOT NULL CHECK (btrim(mode) <> ''),
    format VARCHAR(120) NOT NULL CHECK (btrim(format) <> '')
);

CREATE TABLE channels.video_settings (
    channel_id UUID PRIMARY KEY REFERENCES channels.production_profile(channel_id) ON DELETE CASCADE,
    min_seconds INTEGER NOT NULL,
    max_seconds INTEGER NOT NULL,
    voice VARCHAR(200) NOT NULL,
    CHECK (min_seconds >= 1 AND min_seconds <= max_seconds AND max_seconds <= 86400)
);

INSERT INTO channels.production_profile (channel_id, mode, format)
SELECT id, 'narrated-video@1', format FROM channels.profile;
INSERT INTO channels.video_settings (channel_id, min_seconds, max_seconds, voice)
SELECT id, min_minutes * 60, max_minutes * 60, voice FROM channels.profile;

ALTER TABLE channels.profile
    DROP COLUMN format,
    DROP COLUMN min_minutes,
    DROP COLUMN max_minutes,
    DROP COLUMN voice;
