import { Alert, Button } from "@mui/material";
import { useState, type FormEvent, type ReactNode } from "react";

type EditorFormProps = {
  children: ReactNode;
  submitLabel: string;
  onSave: (fields: FormData) => Promise<void>;
  onCancel?: () => void;
};

export function EditorForm({
  children,
  submitLabel,
  onSave,
  onCancel,
}: EditorFormProps) {
  const [error, setError] = useState("");
  const [saving, setSaving] = useState(false);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (saving) return;
    const fields = new FormData(event.currentTarget);
    setSaving(true);
    setError("");
    try {
      await onSave(fields);
    } catch (reason) {
      setError(
        reason instanceof Error
          ? reason.message
          : "Save failed. Please try again.",
      );
    } finally {
      setSaving(false);
    }
  }

  return (
    <form onSubmit={submit}>
      <fieldset className="editor-fields" disabled={saving}>
        {children}
        {error && (
          <Alert severity="error">{error} Your edits are still here.</Alert>
        )}
        <div className="actions">
          {onCancel && <Button onClick={onCancel}>Cancel</Button>}
          <Button variant="contained" type="submit" disabled={saving}>
            {saving ? "Saving…" : submitLabel}
          </Button>
        </div>
      </fieldset>
    </form>
  );
}
