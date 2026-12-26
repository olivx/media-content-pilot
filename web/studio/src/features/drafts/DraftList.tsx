import { useState } from "react";
import { Button } from "@mui/material";
import { EditorDialog } from "../../components/EditorDialog";
import { QueryStatus } from "../../components/QueryStatus";
import { DraftForm } from "./DraftForm";
import type { Draft } from "./models";
import { useDrafts } from "./queries";

export function DraftList({ channelId }: { channelId: string }) {
  const drafts = useDrafts(channelId);
  const [editor, setEditor] = useState<{ draft?: Draft }>();

  return (
    <>
      <div className="row drafts">
        <h2>Production drafts</h2>
        <Button variant="contained" onClick={() => setEditor({})}>
          + New draft
        </Button>
      </div>
      <QueryStatus
        error={drafts.error}
        loading={drafts.isPending}
        retry={() => void drafts.refetch()}
      />
      {drafts.isSuccess && !drafts.data.length && (
        <div className="empty">
          <strong>No drafts yet</strong>
          <p>Start with a working title and describe your idea.</p>
        </div>
      )}
      {drafts.data?.map((draft) => (
        <button
          key={draft.id}
          className="card draft"
          onClick={() => setEditor({ draft })}
        >
          <span>
            <strong>{draft.title}</strong>
            {draft.idea && <span className="excerpt">{draft.idea}</span>}
          </span>
          <span className="link">Edit draft</span>
        </button>
      ))}
      {editor && (
        <EditorDialog title={editor.draft ? "Edit draft" : "New draft"}>
          <DraftForm
            channelId={channelId}
            draft={editor.draft}
            onClose={() => setEditor(undefined)}
          />
        </EditorDialog>
      )}
    </>
  );
}
