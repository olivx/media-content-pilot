"""A local credential for one trusted caller, replaceable at composition time."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from hashlib import sha256
from hmac import compare_digest
from typing import Annotated

from fastapi import Depends, HTTPException, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer


@dataclass(frozen=True)
class Identity:
    subject: str
    grants: frozenset[tuple[int, str]]


class Verifier(ABC):
    @abstractmethod
    def verify(self, token: str) -> Identity | None: ...


class LocalKey(Verifier):
    def __init__(self, secret: str, caller: Identity):
        if len(secret) < 32 or not secret.isascii() or any(c.isspace() for c in secret):
            raise ValueError("Supply a randomly generated bearer secret")
        self._digest = sha256(secret.encode()).digest()
        self._caller = caller

    def verify(self, token: str) -> Identity | None:
        digest = sha256(token.encode()).digest()
        return self._caller if compare_digest(digest, self._digest) else None


class Gate:
    def __init__(self, verifier: Verifier):
        self._verifier = verifier
        self._rules: dict[tuple[str, str], str] = {}

    def require(self, method: str, path: str, permission: str) -> None:
        key = method, path
        if not permission.strip() or key in self._rules:
            raise ValueError("Missing or duplicate access rule")
        self._rules[key] = permission

    def __call__(
        self,
        request: Request,
        credentials: Annotated[
            HTTPAuthorizationCredentials | None, Depends(HTTPBearer(auto_error=False))
        ],
    ) -> None:
        rule = self._rules.get((request.method, request.scope["route"].path))
        if rule is None:
            raise HTTPException(403)
        caller = self._verifier.verify(credentials.credentials) if credentials else None
        if caller is None:
            raise HTTPException(401, headers={"WWW-Authenticate": "Bearer"})
        workspace = request.path_params.get("workspace_id")
        if not isinstance(workspace, int) or (workspace, rule) not in caller.grants:
            raise HTTPException(403)
        request.state.caller = caller
