#!/bin/sh
set -eu
export DB_NAME=media_pilot_test
export DB_PORT=${TEST_DB_PORT:-55433}
project="mp-integration-$$"
compose() { docker compose --env-file .env.local -p "$project" "$@"; }
trap 'compose down -v' EXIT
compose up -d --wait db
compose run --rm migrate
compose run --rm migrate
"${UV:-uv}" run --env-file .env.local pytest tests/integration
