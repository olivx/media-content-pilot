import { TextField } from "@mui/material";
import { EditorForm } from "../../components/EditorForm";
import { readText } from "../../components/formFields";
import type { Draft } from "./models";
import { useSaveDraft } from "./queries";

type DraftFormProps = {
  channelId: string;
  draft?: Draft;
  onClose: () => void;
};

export function DraftForm({ channelId, draft, onClose }: DraftFormProps) {
  const save = useSaveDraft(channelId, draft);
  async function saveContent(fields: FormData) {
    await save.mutateAsync({
      title: readText(fields, "title"),
      idea: readText(fields, "idea"),
    });
    onClose();
  }

  return (
    <EditorForm
      submitLabel={draft ? "Save changes" : "Save draft"}
      onSave={saveContent}
      onCancel={onClose}
    >
      <TextField
        required
        name="title"
        label="Working title"
        defaultValue={draft?.title}
        inputProps={{ maxLength: 180 }}
      />
      <TextField
        name="idea"
        label="Idea"
        multiline
        minRows={5}
        defaultValue={draft?.idea}
        inputProps={{ maxLength: 8000 }}
      />
    </EditorForm>
  );
}
