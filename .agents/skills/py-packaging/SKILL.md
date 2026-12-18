---
name: py-packaging
description: Set up Python project metadata, dependencies and reproducible environments.
---

Declare supported Python versions and direct runtime dependencies in pyproject.toml. Keep tests, formatting and type tooling in a development group. Use the established lock workflow or uv for a new project. Keep package sources portable and credentials external.

## Verify

Synchronize a clean environment from the lock and run an import smoke test. Check that runtime imports succeed without development-only packages.
