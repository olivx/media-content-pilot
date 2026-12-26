import { Button } from "@mui/material";
import { ChannelHero } from "../../components/ChannelHero";
import { describeDuration } from "./production";
import type { Channel } from "./models";

type ChannelProfileProps = {
  channel: Channel;
  onEdit: () => void;
};

export function ChannelProfile({ channel, onEdit }: ChannelProfileProps) {
  const production = channel.production_profile;
  const video = production?.video;
  const description = [
    channel.channel_type,
    channel.language,
    production?.format,
    video && describeDuration(video),
  ]
    .filter(Boolean)
    .join(" · ");
  return (
    <div className="card">
      <ChannelHero
        eyebrow="CHANNEL PROFILE"
        title={channel.name}
        description={description}
      >
        <Button variant="outlined" onClick={onEdit}>
          Edit channel
        </Button>
      </ChannelHero>
      <dl className="profile-details">
        <div>
          <dt>Audience</dt>
          <dd>{channel.audience}</dd>
        </div>
        {channel.preferred_platform && (
          <div>
            <dt>Preferred platform</dt>
            <dd>{channel.preferred_platform}</dd>
          </div>
        )}
        {production && (
          <div>
            <dt>Production mode</dt>
            <dd>{production.mode}</dd>
          </div>
        )}
        {video?.voice && (
          <div>
            <dt>Voice</dt>
            <dd>{video.voice}</dd>
          </div>
        )}
        {channel.references && (
          <div>
            <dt>Creative references</dt>
            <dd>{channel.references}</dd>
          </div>
        )}
      </dl>
    </div>
  );
}
