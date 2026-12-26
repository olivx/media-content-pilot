import { Dialog, DialogContent, DialogTitle } from "@mui/material";
import type { ReactNode } from "react";

type EditorDialogProps = {
  title: string;
  children: ReactNode;
};

export function EditorDialog({ title, children }: EditorDialogProps) {
  return (
    <Dialog open fullWidth maxWidth="sm" aria-labelledby="editor-title">
      <DialogTitle id="editor-title">{title}</DialogTitle>
      <DialogContent>{children}</DialogContent>
    </Dialog>
  );
}
