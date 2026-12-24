export type DraftContent = { title: string; idea: string };
export type Draft = DraftContent & {
  id: string;
  channel_id: string;
  version: number;
};
