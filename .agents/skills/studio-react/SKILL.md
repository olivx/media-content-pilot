---
name: studio-react
description: Implement or refactor the Media Pilot Studio in React, TypeScript, TanStack Query and MUI. Use for feature forms, API hooks, visual consistency and browser regressions.
---

Keep the entry point limited to mounting React. Compose providers and the theme at the application boundary. Group UI, typed models, named API operations and query hooks by feature under `web/studio/src/features`. Share the HTTP transport, editor controls and theme tokens where behavior repeats. Keep hex colors in the palette.

Include the owning channel and relevant parameters in cache keys. Invalidate the affected data after successful writes. Bind edits to the original record and version. Preserve unsaved input after a failed save or conflict, and never silently replay a stale write against a newer version.

Use domain-neutral labels until a mode needs specific inputs. Populate defaults from the catalog, isolate overrides per channel and omit incompatible fields when changing modes. Keep draft text independent of production settings.

## Verify

Use the project's locked pnpm dependencies and configured scripts. For JSX runtime resolution errors, check the workspace installation and TypeScript project before editing imports. Exercise affected flows with two channels, a failed save, a reload and a narrow viewport. Run write-capable browser checks against disposable data. Report which checks used an actual API.
