import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { createDraft, listDrafts, updateDraft } from "./api";
import type { Draft, DraftContent } from "./models";

const draftsKey = (channelId: string) => ["drafts", channelId] as const;

export function useDrafts(channelId: string) {
  return useQuery({
    queryKey: draftsKey(channelId),
    queryFn: () => listDrafts(channelId),
  });
}

export function useSaveDraft(channelId: string, previous?: Draft) {
  const client = useQueryClient();
  return useMutation({
    mutationFn: (content: DraftContent) =>
      previous
        ? updateDraft(previous, content)
        : createDraft(channelId, content),
    onSuccess: (draft) =>
      client.invalidateQueries({ queryKey: draftsKey(draft.channel_id) }),
  });
}
