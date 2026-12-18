---
name: py-api-auth
description: Implement incoming authentication and scope enforcement for FastAPI.
---

Attach Security at route registration. Use the configured identity provider or vetted validator to check credentials, validity, intended audience and required scopes. Keep authenticated identity request-local. Avoid logging tokens. Keep business resource checks separate from credential validation.

## Verify

Intercept all identity-provider calls. Test missing and invalid credentials, insufficient scope and authorized access on the mounted route. Confirm rejected requests never mutate state.

## Changing providers

Use a verifier with a single verify(token) method. Start with a randomly generated, externally supplied secret per trusted client over TLS, bound to explicit workspace grants. Reject missing configuration. A shared key cannot identify individual users.

For an external provider, adapt assets/provider.py. Supply an SDK validator that checks signature, issuer, time bounds and audience. Resolve the verified issuer and subject against trusted membership data to create the same application identity. Invalid tokens return None. Provider outages must fail closed. Handle availability errors centrally. Never trust decoded claims alone or fall back to a local key on failure.

Select exactly one verifier in the composition root. Keep endpoint classes, permissions and database filters unchanged. Run identical denial tests before cutover, revoke local credentials after switching and verify old tokens fail.
