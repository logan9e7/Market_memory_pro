# Checkpoint 10 — Integration validation and request resilience

## Product handover
A dependable dashboard must fail clearly when the API stalls, the server is unreachable, or a proxy returns non-JSON content. A timeout must never be presented as proof that a server-side mutation was rolled back; users should inspect state before retrying sensitive actions.

## Repository audit
The default-branch README documents the supported validation commands:
- `.venv/bin/python -m unittest discover -s tests -v`
- `node --check web/app.js`
- Optional browser smoke: `python tests/browser_smoke.py` with Playwright and Chromium.

The previous checkpoint 09 handover described a 15-second AbortController implementation, but the actual `web/app.js` fetched from `main` still used an unbounded fetch and directly parsed JSON. The previously described `tests/test_frontend_resilience.py` was also absent from the default branch. This checkpoint corrects that discrepancy by implementing the change and adding the test file on an isolated branch.

## Engineering changes
- Bound the shared API request and response parsing path to 15 seconds with AbortController.
- Distinguish timeout from network failure.
- Convert invalid/non-JSON responses into a readable error.
- Preserve server-provided HTTP detail and the existing 401 sign-in behavior.
- Always clear the timeout in a finally block.
- Add source-contract regression tests for timeout cleanup, network/JSON errors and authentication expiry.

## Validation status
Changes were committed to an isolated branch. This environment has GitHub repository access but no checked-out runtime or shell attached to the repository, so Python unittest, Node syntax and Playwright browser tests have not been run here. GitHub Actions status must be checked against the resulting commit before this change is considered validated.

## Safety note
A client timeout only ends the browser's wait; it does not guarantee cancellation or rollback of a server-side mutation. Before retrying an approval or other non-idempotent action after a timeout, refresh the state and verify whether the server recorded it.

## Next handover
Run the README validation commands in CI or a repository checkout, inspect failures, and test timeout behavior against a deliberately delayed API response. Then verify approval idempotency after a client timeout.
