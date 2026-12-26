import { fetchStudioJson } from "../../api/http";
import type { Channel, Mode, Profile } from "./models";

const path = "/channels";

export function listChannels() {
  return fetchStudioJson<Channel[]>(path, { method: "GET" });
}

export function createChannel(profile: Profile) {
  return fetchStudioJson<Channel>(path, { method: "POST", body: profile });
}

export function updateChannel(channel: Channel, profile: Profile) {
  return fetchStudioJson<Channel>(`${path}/${channel.id}`, {
    method: "PUT",
    body: { ...profile, version: channel.version },
  });
}

export function listModes() {
  return fetchStudioJson<Mode[]>(path + "/modes", { method: "GET" });
}
