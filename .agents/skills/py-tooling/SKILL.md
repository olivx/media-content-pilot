---
name: py-tooling
description: Change Python packaging, uv locks, Make targets, Ruff or mypy configuration.
---

Use the project's Python version and uv lock workflow. Declare runtime dependencies directly and keep test, formatting and type tools in development groups. Check clean synchronization and imports without development dependencies. Keep credentials outside package metadata.

Configure Ruff and mypy in `pyproject.toml`. Limit suppressions to a specific diagnostic and explain why. Check changed modules and callers. Run formatting checks, lint and type checks separately from mutation commands.

For Make targets, use an overridable runner and declare phony targets. Keep `check` read-only and `fix` explicit. Align CI and local commands. Inspect recipes before executing them, verify failures propagate and change generators instead of generated files.
