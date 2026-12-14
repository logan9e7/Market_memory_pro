# Checkpoint 09 — Dashboard request resilience

## Product handover
The existing dashboard already exposes overview metrics, discovery, journal, strategies, opportunities, paper orders, quant and account views. It must not show fabricated performance while realized fill accounting is absent. This checkpoint therefore improves a cross-cutting usability failure: requests that hang, return non-JSON errors, or fail at the network layer must produce an actionable state rather than an opaque browser exception.

## Engineering change
- Shared `api()` client now bounds requests to 15 seconds with AbortController.
- Timeout, unreachable-server, unreadable-response and HTTP errors produce explicit user-facing messages.
- The timer is always cleared.
- Existing 401 behavior still returns the user to authentication.
- Existing submit() handlers continue to show the error in the shared live notice; no data is claimed saved when the request fails.

## Acceptance criteria
1. Every shared API request has a 15-second bound.
2. Timeout and network failure have distinct, actionable messages.
3. Non-JSON response bodies do not leak parsing exceptions.
4. HTTP errors retain server detail where available.
5. Authentication expiry still invokes the sign-in flow.
6. No mock P&L or simulated live market data is added.

## Validation
A source-contract regression test was added. It has not yet been executed in this environment. Browser smoke testing and the full unittest suite remain required before release. The timeout is a client wait bound, not proof that a server-side operation was rolled back; idempotent request IDs remain important for retry safety.

## Next handover
Run the full Python suite, JavaScript syntax check and optional Playwright smoke test. Then review error copy on mobile and verify all mutation endpoints with request-idempotency semantics before paper-trading validation.
