from abc import ABC, abstractmethod
from collections.abc import Callable
from contextlib import AbstractContextManager

import click
from lagom import Container


class Rebuild(ABC):
    @abstractmethod
    def execute(self, revision_id: int, *, preview: bool) -> str: ...


def commands(
    container: Container, begin: Callable[[], AbstractContextManager]
) -> click.Group:
    rebuild = container[Rebuild]

    @click.group()
    def cli() -> None:
        """Maintain published revisions."""

    @cli.command()
    @click.argument("revision_id", type=click.IntRange(min=1))
    @click.option("--apply", is_flag=True, help="Execute the proposed change.")
    def reindex(revision_id: int, apply: bool) -> None:
        with begin():
            summary = rebuild.execute(revision_id, preview=not apply)
        click.echo(summary)

    return cli
