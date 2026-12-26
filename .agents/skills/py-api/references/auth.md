# Protected surfaces

Keep the trusted loopback Studio free of mandatory credentials. Before enabling network access, review the exposure and agree on an access model. Preserve existing protections.

For a protected surface, attach the appropriate dependency at route registration. Use the configured identity provider or vetted validator to check credentials, validity, intended audience and required scopes. Keep authenticated identity request-local. Avoid logging tokens. Keep business resource checks separate from credential validation.

## Verify

Intercept all identity-provider calls. Test missing and invalid credentials, insufficient scope and authorized access on the mounted route. Confirm rejected requests never mutate state.

## Changing providers

The sibling modules under [assets](../assets/) form an optional isolated example for a workspace API. Run `pytest assets/test_resources.py` from this skill directory with FastAPI, httpx and Lagom installed. Its route registry and workspace model apply only to the example.

Implement the verifier ABC. If a trusted-client key is selected, use a randomly generated, externally supplied secret per client over TLS, bound to explicit grants. Reject missing configuration. A shared key cannot identify individual users.

For an external provider, adapt [the provider example](../assets/provider.py). Supply an SDK validator that checks signature, issuer, time bounds and audience. Resolve the verified issuer and subject against trusted membership data to create the same application identity. Invalid tokens return None. Provider outages must fail closed. Handle availability errors centrally. Never trust decoded claims alone or fall back to a local key on failure.

Select exactly one verifier in the composition root. Keep endpoint classes, permissions and database filters unchanged. Run identical denial tests before cutover, revoke local credentials after switching and verify old tokens fail.

## Optional workspace permission matrix

Use [the access cases](../assets/access_cases.py) to drive a mounted API test. Each identity must come from a test verifier. Include a valid identity whose grant applies only to another workspace. Combine workspace and permission in one grant to prevent mixing roles across memberships. Check resource ownership again in persistence. A workspace ID in a URL is only a requested target. Verify membership against trusted identity. Scope repository queries to the authorized owner. Apply a consistent disclosure policy for forbidden and absent records.
