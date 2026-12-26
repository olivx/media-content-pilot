import { Button } from "@mui/material";
import type { Channel } from "./models";

type ChannelNavigationProps = {
  channels: Channel[];
  activeId: string;
  onSelect: (id: string) => void;
  onCreate: () => void;
};

export function ChannelNavigation({
  channels,
  activeId,
  onSelect,
  onCreate,
}: ChannelNavigationProps) {
  return (
    <aside>
      <div className="row">
        <h2>Channels</h2>
        <Button onClick={onCreate}>+ New channel</Button>
      </div>
      <nav className="channel-nav" aria-label="Channels">
        {channels.map((channel) => (
          <button
            key={channel.id}
            type="button"
            aria-current={channel.id === activeId}
            onClick={() => onSelect(channel.id)}
          >
            <b>{channel.name.slice(0, 1).toUpperCase()}</b>
            <span>{channel.name}</span>
          </button>
        ))}
      </nav>
    </aside>
  );
}
