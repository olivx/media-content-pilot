"""Translate an already validated identity into application grants."""

from collections.abc import Callable
from dataclasses import dataclass

from security import Identity, Verifier


@dataclass(frozen=True)
class VerifiedSubject:
    issuer: str
    subject: str


class Provider(Verifier):
    def __init__(
        self,
        validate: Callable[[str], VerifiedSubject | None],
        resolve: Callable[[VerifiedSubject], Identity | None],
    ):
        self._validate = validate
        self._resolve = resolve

    def verify(self, token: str) -> Identity | None:
        subject = self._validate(token)
        if subject is None:
            return None
        return self._resolve(subject)
