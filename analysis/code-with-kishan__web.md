# code-with-kishan/web (StadiumIQ)

1. **Leaderboard context:** Utkarsh Singh Yadav, Challenge 4 (FIFA 2026 stadium operations), **97.50**. The score is his Challenge 4 row only.
2. **Stack and layout:** React 19/TypeScript/Vite client and Express/Node API, with Firebase Functions; repo root is the workspace. Client features live under `client/`, server under `server/`, infrastructure and functions are separated.
3. **AI:** Gemini 2.5 Flash explains verified venue data and turns deterministic crowd thresholds/live snapshots into actions. README describes Zod-checked requests, timeouts, retry, TTL caching and sanitized errors; exact output-validation schema was not independently inspected.
4. **Tests:** README advertises 100% line coverage, Jest and Supertest server tests, plus Testing Library and jest-axe. Test count and e2e browser coverage are not specified in the reviewed README; tests not run.
5. **Automation and types:** CI and CodeQL workflow badges are present; README claims strict TypeScript and provides lint/typecheck/test tasks. Prettier/format config is present in the tracked tree; strict flags not independently verified.
6. **Security:** Zod boundary validation, Helmet, rate limiting, timeouts, sanitized error envelope and server-side secret storage are described; `SECURITY.md` exists. README says the dashboard is anonymous/read-only and telemetry is simulated, a production limitation.
7. **Accessibility:** README claims keyboard/screen-reader support; separate a11y tests use jest-axe. No observed test execution or Lighthouse result.
8. **Efficiency:** Client route splitting, gzip compression, hashed-asset caching and TTL caches are described. Bundle size not stated in the reviewed excerpt.
9. **Docs/evidence:** Detailed architecture, assumptions, feature mapping and deployment information; specifically discloses a static venue dataset and simulated IoT state. Coverage badge/claims remain unverified.
10. **Google services:** Gemini, Cloud Run, Firestore, Firebase Auth/Functions/Hosting, Cloud Build, Cloud Logging, Maps and Secret Manager (README service list is extensive).
11. **Git history:** 7 commits, 1 remote branch; first and latest commit 2026-07-15 (dates proxy GitHub creation/push fields).
12. **PromptWars clue/red flags:** README credits the project to “Hack2skill PromptWars Virtual Week 4.” README is substantial and contains testable assumptions; production operation would need real telemetry and authenticated staff controls.