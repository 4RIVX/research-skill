# Programmer-NITIN/CareSync-AI

1. **Leaderboard context:** Nitin Patidar, Challenge 1 (large physical events), **97.11**. This health-care repo is a different PromptWars event/project; the score is not a repo score.
2. **Stack and layout:** The active app is nested under `caresync-ai/`: React 18/Vite/TypeScript frontend and Express/Node/TypeScript backend; `backend/src/server.ts` is the server entry, `frontend/src/main.tsx` the UI entry. Root also contains standalone design mockups.
3. **AI:** Gemini 2.0 Flash generates health summaries, risk JSON and recommendations; missing key/demo mode and caught exceptions return mock responses. `gemini.service.ts` interpolates patient data into prompts and `assessRisk` parses JSON without schema validation; no explicit prompt-injection defense is documented.
4. **Tests:** 4 backend Jest test files and 3 frontend Vitest test files are tracked; frontend coverage uses V8. No declared total case count or e2e suite was found in the reviewed inventory; tests were not run.
5. **Automation and types:** Backend has Jest, TypeScript, ESLint; frontend has Vitest and ESLint. Root Husky/Prettier and Cloud Build files exist. A frontend TS config exists, but strictness was not verified; no CI workflow was found in the tracked paths reviewed.
6. **Security:** Firebase token/RBAC middleware, Zod validation, Helmet and cache middleware are present. Medical prompt content includes identifying patient fields; risk JSON is unvalidated after parsing. README’s demo-mode claim should not be read as clinical validation. No `SECURITY.md` was found.
7. **Accessibility:** README claims WCAG-compliant design and dark mode; no axe/e2e accessibility test evidence was found.
8. **Efficiency:** Backend cache middleware, Docker and Cloud Run are present; no measured bundle or lazy-loading claim was verified.
9. **Docs/evidence:** Nested README outlines product and stack but its clone URL is a placeholder (`your-repo`); tracked tests/config are modest. It gives no criteria-to-test matrix or limitations section in the reviewed text.
10. **Google services:** Gemini API, Firebase Auth, Firestore, Cloud Storage and Cloud Run are named.
11. **Git history:** 5 commits, 1 remote branch; first and latest commits are 2026-04-04. These commit dates proxy repository creation/last push for this snapshot.
12. **PromptWars clue/red flags:** GitHub description quote recorded in `results.md`: “for promptwars.” The README itself says “Google Cloud hackathon,” not PromptWars; prompt data handling and unvalidated AI JSON are implementation risks.