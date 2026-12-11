# Auenchanters/Virtual-PromptWars (VenueFlow)

1. **Leaderboard context:** Utkarsh Singh Yadav, Challenge 3 (carbon footprint), **97.50**. The README maps this repo to the physical-event challenge; the score belongs only to his carbon-footprint leaderboard row.
2. **Stack and layout:** React/TypeScript/Vite client; Node 18/Express/TypeScript API; Firebase Functions and separate infra. Entry points are under `frontend/`, `backend/` and `functions/`.
3. **AI:** Gemini 2.5 Flash handles grounded Q&A, crowd outlook and itineraries using venue data; crowd thresholds remain deterministic. Timeout/cache/retry behavior and fallback guidance are described, but no model-output schema is cited in the reviewed section.
4. **Tests:** Jest/ts-jest/Supertest backend, Testing Library and jest-axe frontend, plus function tests. README advertises unit/integration quality gates but no total case count or e2e browser suite; tests not run.
5. **Automation and types:** README claims strict TypeScript and Cloud Build pipeline (lint, test, Docker, deploy); code formatting is configured in repo. No strict TS flags were independently inspected.
6. **Security:** Helmet, XSS cleanup, Zod validation, rate limits, explicit CORS, error sanitization and Secret Manager are described. Staff mode uses a shared `X-Staff-Key`, a weaker production boundary than managed per-user authorization. `SECURITY.md` exists.
7. **Accessibility:** README claims WCAG 2.1 AA, screen-reader support and keyboard access. No Lighthouse/axe measured result was verified here.
8. **Efficiency:** 30-second data cache, compressed assets, client route splitting, cached database reads; no verified bundle size.
9. **Docs/evidence:** Extensive problem-to-feature table, architecture, service inventory and project tree. Assumptions disclose simulated telemetry; production would require real venue feeds and stronger staff identity.
10. **Google services:** Gemini, Maps JS, Firestore, Realtime Database, Firebase Auth/Hosting/Functions, Cloud Run/Build/Storage/Logging/Scheduler, Pub/Sub, Artifact Registry, Secret Manager (15 claimed).
11. **Git history:** 39 commits, 1 remote branch; first and latest commit 2026-04-17.
12. **PromptWars clue/red flags:** README quote: “PromptWars Hackathon | Hack2Skill × Google Cloud.” README explicitly labels simulated telemetry; public operational claims should be read as demo architecture, not live stadium data.