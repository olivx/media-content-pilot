# Media Pilot

Media Pilot helps a creator plan, produce and review digital media across channels. The first release targets narrated video. The creator can prepare a file for manual upload, see the cost of each step and reuse approved assets within the same channel.

The operator should be able to reject a single caption, keep the approved narration and visuals, and see the cost of the correction before spending more.

**Current state** — The product direction and architecture are documented. The repository contains runnable Python examples and sample YAML recipes. The API, studio, database and production workflows have yet to be built.

## Start here

- [Product roadmap](docs/planning/roadmap.md) — first use, MVP, beta, V1 and delivery forecasts.
- Read the [product vision](docs/product/README.md) and [channel configuration and asset rules](docs/product/art-direction.md).
- Review the [architecture](docs/architecture/README.md) and [decision records](docs/decisions/README.md).
- Review the [MVP scope](docs/planning/mvp.md) and [delivery tickets](docs/planning/board.md). Resume work from the [session handoff](docs/planning/status.md). See the [documentation index](docs/README.md) for the complete map.

## Try the local examples

From the repository root, run the standard-library tests with Python 3.8 or newer.

```sh
python -B docs/architecture/06-examples/test_demo.py
```

The three tests cover correction and reuse, duplicate scene IDs and damaged reports. The [lab](docs/architecture/06-examples/README.md) walks through a blocked assembly and its recovery.

With PyYAML installed, inspect the two sample task graphs.

```sh
python -B docs/architecture/06-examples/plan.py
```

For three items, expect 24 video tasks and 11 catalog tasks. Neither example needs credentials, a database or paid model calls. These are reference checks only.

## Development direction

Build a modular monolith in a monorepo. Start locally with Python, FastAPI, SQLAlchemy, PostgreSQL, Liquibase and a React studio. Deliver usable vertical slices after a minimal foundation. Evaluate orchestration tools before committing to one.
