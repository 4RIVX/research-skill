# Security and privacy

The demo has no network calls, accounts, persistence, or secrets. Its local-only server permits only GET/HEAD, rejects paths outside `public/`, and sends CSP, `nosniff`, and referrer-policy headers. No external security audit was run.