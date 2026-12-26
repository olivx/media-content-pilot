export type VideoSettings = {
  min_seconds: number;
  max_seconds: number;
  voice: string;
};

export type ProductionProfile = {
  mode: string;
  format: string;
  video: VideoSettings | null;
};

export type Mode = {
  id: string;
  name: string;
  media_type: "video" | "document";
  workflow: string;
  format: string;
  video: VideoSettings | null;
};

export type Profile = {
  name: string;
  audience: string;
  language: string;
  channel_type: string;
  preferred_platform: string;
  production_profile: ProductionProfile | null;
  references: string;
};

export type Channel = Profile & { id: string; version: number };
