import { fetchStudioJson } from "../../api/http";
import type { Draft, DraftContent } from "./models";

const draftsPath = (channelId: string) => `/channels/${channelId}/drafts`;

export function listDrafts(channelId: string) {
  return fetchStudioJson<Draft[]>(draftsPath(channelId), { method: "GET" });
}

export function createDraft(channelId: string, content: DraftContent) {
  return fetchStudioJson<Draft>(draftsPath(channelId), {
    method: "POST",
    body: content,
  });
}

export function updateDraft(draft: Draft, content: DraftContent) {
  return fetchStudioJson<Draft>(`${draftsPath(draft.channel_id)}/${draft.id}`, {
    method: "PUT",
    body: { ...content, version: draft.version },
  });
}
