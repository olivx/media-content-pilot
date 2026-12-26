import { TextField } from "@mui/material";
import { useState } from "react";
import { QueryStatus } from "../../components/QueryStatus";
import type { ProductionProfile, VideoSettings } from "./models";
import { describeDuration } from "./production";
import { useModes } from "./queries";

const seconds = { min: 1, max: 86400 };

function VideoFields({ video }: { video: VideoSettings }) {
  return (
    <>
      <div className="pair">
        <TextField
          required
          name="min_seconds"
          label="Min. seconds"
          type="number"
          defaultValue={video.min_seconds}
          inputProps={seconds}
        />
        <TextField
          required
          name="max_seconds"
          label="Max. seconds"
          type="number"
          defaultValue={video.max_seconds}
          inputProps={seconds}
        />
      </div>
      <TextField
        name="voice"
        label="Voice preference"
        placeholder="Warm, conversational"
        defaultValue={video.voice}
        inputProps={{ maxLength: 200 }}
      />
    </>
  );
}

export function ProductionFields({
  saved,
}: {
  saved?: ProductionProfile | null;
}) {
  const catalog = useModes();
  const [selected, setSelected] = useState(saved?.mode ?? "");
  const modes = catalog.data ?? [];
  const mode = modes.find((item) => item.id === selected);
  const settings = saved?.mode === selected ? saved : mode;

  return (
    <>
      <h2>Production preferences</h2>
      <QueryStatus
        error={catalog.error}
        loading={catalog.isPending}
        retry={() => void catalog.refetch()}
      />
      <TextField
        select
        name="mode"
        label="Production mode"
        SelectProps={{ native: true }}
        InputLabelProps={{ shrink: true }}
        value={selected}
        onChange={(event) => setSelected(event.target.value)}
        helperText={
          mode
            ? `Workflow · ${mode.workflow} · Planning only`
            : "You can choose a mode later."
        }
      >
        <option value="">No production mode</option>
        {selected && !mode && <option value={selected}>{selected}</option>}
        {modes.map((item) => (
          <option key={item.id} value={item.id}>
            {item.name}
            {item.video && " · " + describeDuration(item.video)}
          </option>
        ))}
      </TextField>
      {settings && (
        <TextField
          key={selected}
          required
          name="format"
          label="Format"
          defaultValue={settings.format}
          inputProps={{ maxLength: 120 }}
        />
      )}
      {settings?.video && (
        <VideoFields key={"video-" + selected} video={settings.video} />
      )}
    </>
  );
}
