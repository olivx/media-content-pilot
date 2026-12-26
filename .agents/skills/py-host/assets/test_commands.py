from contextlib import nullcontext

from click.testing import CliRunner
from commands import Rebuild, commands
from lagom import Container


def test_preview():
    class Plan(Rebuild):
        def execute(self, revision_id, *, preview):
            return "preview" if preview else "apply"

    container = Container()
    container[Rebuild] = Plan()
    cli = commands(container, nullcontext)
    runner = CliRunner()
    assert runner.invoke(cli, ["reindex", "0"]).exit_code == 2
    assert runner.invoke(cli, ["reindex", "3"]).output.strip() == "preview"
    assert runner.invoke(cli, ["reindex", "3", "--apply"]).output.strip() == "apply"
