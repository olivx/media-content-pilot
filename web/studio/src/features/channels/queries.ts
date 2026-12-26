import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { createChannel, listChannels, listModes, updateChannel } from "./api";
import type { Channel, Profile } from "./models";

const channelsKey = ["channels"] as const;

export function useChannels() {
  return useQuery({ queryKey: channelsKey, queryFn: listChannels });
}

export function useSaveChannel(previous?: Channel) {
  const client = useQueryClient();
  return useMutation({
    mutationFn: (profile: Profile) =>
      previous ? updateChannel(previous, profile) : createChannel(profile),
    onSuccess: () => client.invalidateQueries({ queryKey: channelsKey }),
  });
}

export function useModes() {
  return useQuery({ queryKey: ["production-modes"], queryFn: listModes });
}
