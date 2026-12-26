import { useState } from "react";
import { ChannelHero } from "./components/ChannelHero";
import { EditorDialog } from "./components/EditorDialog";
import { QueryStatus } from "./components/QueryStatus";
import { ChannelForm } from "./features/channels/ChannelForm";
import { ChannelNavigation } from "./features/channels/ChannelNavigation";
import { ChannelProfile } from "./features/channels/ChannelProfile";
import type { Channel } from "./features/channels/models";
import { useChannels } from "./features/channels/queries";
import { DraftList } from "./features/drafts/DraftList";

export function Studio() {
  const [selected, setSelected] = useState(() => window.location.hash.slice(1));
  const [editor, setEditor] = useState<{ channel?: Channel }>();
  const channels = useChannels();
  const list = channels.data ?? [];
  const active = list.find((channel) => channel.id === selected) ?? list[0];

  function openChannel(id: string) {
    window.history.replaceState(null, "", "#" + id);
    setSelected(id);
  }

  function onSaved(channel: Channel) {
    openChannel(channel.id);
    setEditor(undefined);
  }

  return (
    <main className={active ? "workspace" : "welcome"}>
      {active && (
        <ChannelNavigation
          channels={list}
          activeId={active.id}
          onSelect={openChannel}
          onCreate={() => setEditor({})}
        />
      )}
      <section>
        <QueryStatus
          error={channels.error}
          loading={channels.isPending}
          retry={() => void channels.refetch()}
        />
        {!active && channels.isSuccess && (
          <div className="card onboarding">
            <ChannelHero
              eyebrow="CHANNEL SETUP"
              title="Create your first channel"
              description="Set the creative direction for your drafts."
            />
            <ChannelForm onSaved={onSaved} />
          </div>
        )}
        {active && (
          <>
            <ChannelProfile
              channel={active}
              onEdit={() => setEditor({ channel: active })}
            />
            <DraftList key={active.id} channelId={active.id} />
          </>
        )}
      </section>
      {editor && (
        <EditorDialog title={editor.channel ? "Edit channel" : "New channel"}>
          <ChannelForm
            channel={editor.channel}
            onCancel={() => setEditor(undefined)}
            onSaved={onSaved}
          />
        </EditorDialog>
      )}
    </main>
  );
}
