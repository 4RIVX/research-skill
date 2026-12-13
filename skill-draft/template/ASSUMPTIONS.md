# Assumptions and limitations

- No challenge brief was selected; this is an adaptable starter, not a completed submission.
- Demo mode returns generic text and does not provide domain advice or live data.
- Gemini is optional and called server-side only. A configured model prompt must be grounded in the selected brief and verified data before release.
- The in-memory rate limiter is process-local; use shared storage in a scaled deployment and configure trusted proxy identity explicitly.
- No database, authentication, deployment target, or Google Cloud project is configured.
- Playwright/axe is an automated smoke check, not proof of full WCAG conformance.
- Score effects are unknown; all future factual claims require a source or reproducible measurement.