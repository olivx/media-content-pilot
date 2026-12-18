---
name: py-makefile
description: Create a small Makefile for Python development and CI.
---

Expose check, fix, unit and integration targets when supported. Declare phony targets. Put the environment runner in an overridable variable. Keep check read-only and fixes explicit. Split recipes into included files when concerns grow. Keep local and CI commands aligned.

## Verify

Inspect make -n output, run safe checks and verify a failing test propagates a nonzero exit. Preserve generated files by changing their source configuration.
