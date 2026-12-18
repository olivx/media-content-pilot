"""Translate an already validated identity into application grants."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass(frozen=True)
class VerifiedSubject:
    issuer: str
    subject: str


class Provider(Generic[T]):
    def __init__(
        self,
        validate: Callable[[str], VerifiedSubject | None],
        resolve: Callable[[VerifiedSubject], T | None],
    ):
        self._validate = validate
        self._resolve = resolve

    def verify(self, token: str) -> T | None:
        subject = self._validate(token)
        if subject is None:
            return None
        return self._resolve(subject)
