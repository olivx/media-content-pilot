import { TextField } from "@mui/material";
import { EditorForm } from "../../components/EditorForm";
import { readText } from "../../components/formFields";
import type { Channel, Profile } from "./models";
import { ProductionFields } from "./ProductionFields";
import { readProductionProfile } from "./production";
import { useSaveChannel } from "./queries";

type ChannelFormProps = {
  channel?: Channel;
  onSaved: (channel: Channel) => void;
  onCancel?: () => void;
};

function readProfile(fields: FormData): Profile {
  return {
    name: readText(fields, "name"),
    audience: readText(fields, "audience"),
    language: readText(fields, "language"),
    channel_type: readText(fields, "channel_type"),
    preferred_platform: readText(fields, "preferred_platform"),
    production_profile: readProductionProfile(fields),
    references: readText(fields, "references"),
  };
}

export function ChannelForm({ channel, onSaved, onCancel }: ChannelFormProps) {
  const save = useSaveChannel(channel);
  async function saveProfile(fields: FormData) {
    const saved = await save.mutateAsync(readProfile(fields));
    onSaved(saved);
  }

  return (
    <EditorForm
      submitLabel={channel ? "Save changes" : "Create channel"}
      onSave={saveProfile}
      onCancel={onCancel}
    >
      <TextField
        required
        name="name"
        label="Channel name"
        defaultValue={channel?.name}
        inputProps={{ maxLength: 120 }}
      />
      <TextField
        required
        name="audience"
        label="Target audience"
        defaultValue={channel?.audience}
        inputProps={{ maxLength: 300 }}
      />
      <div className="pair">
        <TextField
          required
          name="language"
          label="Language"
          defaultValue={channel?.language}
          inputProps={{ maxLength: 80 }}
        />
        <TextField
          name="channel_type"
          label="Channel type"
          placeholder="Editorial, shop, education"
          defaultValue={channel?.channel_type}
          inputProps={{ maxLength: 80 }}
        />
      </div>
      <TextField
        name="preferred_platform"
        label="Preferred platform"
        placeholder="Optional destination"
        defaultValue={channel?.preferred_platform}
        inputProps={{ maxLength: 80 }}
      />
      <TextField
        name="references"
        label="Creative references"
        multiline
        minRows={2}
        placeholder="Links, visual notes or style cues"
        defaultValue={channel?.references}
        inputProps={{ maxLength: 4000 }}
      />
      <ProductionFields saved={channel?.production_profile} />
    </EditorForm>
  );
}
