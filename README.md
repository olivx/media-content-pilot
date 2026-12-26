# Media Pilot

Media Pilot helps a creator plan, produce and review digital media across channels. The first release targets narrated video. The creator can prepare a file for manual upload, see the cost of each step and reuse approved assets within the same channel.

The operator should be able to reject a single caption, keep the approved narration and visuals, and see the cost of the correction before spending more.

**Current state** — [MP-053](https://github.com/olivx/media-content-pilot/issues/1) is complete. The first studio screen creates, edits and reopens channel profiles and their production drafts. Media generation and publishing are later deliveries. See the [verification record](docs/planning/phases/01-brief/history.md) for test results and review status.

## Run the local studio

These steps require the MP-053 application files, including `infrastructure/hosts/api/main.py` and `web/studio/src/main.tsx`. The infrastructure and documentation changes can be reviewed before the application is merged.

Use uv with Python 3.12, Docker with Compose v2, Make and Node 22 LTS with Corepack. For standalone pnpm, pass `PNPM=pnpm` to Make. Run commands from the repository root.

1. Run `make setup` to install the versions in `uv.lock` and `web/studio/pnpm-lock.yaml`. First setup requires registry access. If an editor cannot resolve `react/jsx-runtime`, check that setup completed in this checkout and run `make check`.
2. Setup copies [.env.example](.env.example) to `.env.local` only when that file is absent. Set `DB_PASSWORD` in the new file before starting PostgreSQL. Keep the existing password if a volume already exists. Setup leaves existing environment files unchanged.
3. If upgrading an existing studio, stop the previous API, back up the database and review the [migration notes](docs/decisions/0006-production-modes.md#local-upgrade). Run `make up` to start PostgreSQL on port 55432 and apply migrations. Run `make api` in the same terminal.
4. In a second terminal, run `make studio` and open [the local studio](http://127.0.0.1:5173). Vite forwards requests to FastAPI on port 8000.

The studio and API run on loopback without authentication. Use only on a trusted local machine. Stop both development processes and run `make down` to stop PostgreSQL while retaining its named volume.

## Review MP-053

1. Create a channel with just a name, audience and language. Add a draft with a working title and idea. Reload the page.
2. Edit the channel and select **Illustrated document**. Check that only a format is needed. Save and reopen the draft.
3. Select **Short video** and customize the duration in seconds. Create a second channel with the same mode. Verify that its defaults are still 15–45 seconds and that it has no drafts.
4. Try a reversed range, then correct it. Disconnect the API during a save and retry after reconnecting. Check that the form retains your edits.
5. Clear the first channel's mode and refresh. Its draft should remain available.

### Customize a production mode

The [diagram](docs/decisions/0006-production-modes.md#decision) shows how a channel selects one optional mode. Choose **Narrated video** for a starting range of 8–12 minutes. The Studio stores seconds so shorter formats can use the same workflow.

To add a preset, append an entry to [modes.yaml](apps/workflows/modes.yaml). Give both the mode and its workflow a versioned identifier. Keep previous entries available to saved channels. Restart the API and reload the Studio to see the new choice. For example, a fixed-length clip can reuse the existing workflow reference.

```yaml
- id: one-minute-brief@1
  name: One-minute brief
  media_type: video
  workflow: narrated-video@1
  format: Brief
  video:
    min_seconds: 60
    max_seconds: 60
```

Use `media_type: document` and omit `video` for untimed documents. The API exposes the catalog at `GET /api/channels/modes`. Each channel saves its own settings. Workflow references are for planning only. Product links, execution and platform connections are future work.

### Checks

| Command | Purpose |
|---|---|
| `make check` | Formatting, lint, typing and board consistency |
| `make unit` | Domain rules, use cases and local configuration |
| `make integration` | Migrate a separate temporary PostgreSQL project twice, test the API and remove only the test project. Uses port 55433 by default. |
| `make e2e` | Browser test against the running local studio. Use a disposable workspace as this writes two channels and a draft. Install Chromium once with `cd web/studio && corepack pnpm exec playwright install chromium`, or use `PLAYWRIGHT_CHANNEL=chrome make e2e` with Chrome installed. |
| `make fix` | Apply Python lint fixes and format Python and Studio files |

## Start here

- [Product roadmap](docs/planning/roadmap.md) — first use, MVP, beta, V1 and delivery forecasts.
- Read the [product vision](docs/product/README.md) and [channel configuration and asset rules](docs/product/art-direction.md).
- Review the [architecture](docs/architecture/README.md) and [decision records](docs/decisions/README.md).
- Review the [MVP scope](docs/planning/mvp.md) and [active issues](https://github.com/olivx/media-content-pilot/issues) or the [phase snapshot](docs/planning/board.md). Resume work from the [session handoff](docs/planning/status.md). See the [documentation index](docs/README.md) for the complete map.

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
