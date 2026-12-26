import { readText } from "../../components/formFields";
import type { ProductionProfile, VideoSettings } from "./models";

function readVideoSettings(fields: FormData): VideoSettings | null {
  if (!fields.has("min_seconds")) return null;
  const min = Number(readText(fields, "min_seconds"));
  const max = Number(readText(fields, "max_seconds"));
  if (min > max)
    throw new Error("Minimum duration cannot exceed maximum duration.");
  return {
    min_seconds: min,
    max_seconds: max,
    voice: readText(fields, "voice"),
  };
}

export function readProductionProfile(
  fields: FormData,
): ProductionProfile | null {
  const mode = readText(fields, "mode");
  if (!mode) return null;
  return {
    mode,
    format: readText(fields, "format"),
    video: readVideoSettings(fields),
  };
}

export function describeDuration(video: VideoSettings) {
  const { min_seconds: min, max_seconds: max } = video;
  const minutes = min % 60 === 0 && max % 60 === 0;
  const divisor = minutes ? 60 : 1;
  const range =
    min === max ? min / divisor : `${min / divisor}–${max / divisor}`;
  return `${range} ${minutes ? "min" : "s"}`;
}
