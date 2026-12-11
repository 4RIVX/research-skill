# akshayparihardev/Promptwars-Exclusive-Edition-Prudentia (Prudentia)

1. **Leaderboard context:** Akshay Parihar, Challenge 5 (event planning), **97.50**. Prudentia is an Exclusive Edition legal-assistance project; that score does not apply to it.
2. **Stack and layout:** React 19/Vite/TypeScript client; Vercel serverless API with local Express wrapper; PDF.js extraction and Ajv schema validator. `src/logic`, `src/data` and `api/analyze_offer_letter.ts` separate verification, statutes and endpoint.
3. **AI:** Gemini analyzes PDF clauses using exact Indian statute text injected into prompts. Model fallbacks and repair retries are described; Ajv schema, quote verification and number matching constrain outputs. No legal advice is claimed; disclaimer required.
4. **Tests:** README claims **181 deterministic tests / 15 files**, `npm test` and coverage script. No e2e test or percentage gate was stated; tests not run.
5. **Automation and types:** TypeScript/Vite stack; no CI workflow, strictness flag, linter or formatter was confirmed in reviewed docs.
6. **Security:** In-memory PDF processing, no database/accounts/telemetry, environment key and CORS origin are described. Upload/input bounds and request limits were not clear in the reviewed excerpts; no `SECURITY.md` was identified.
7. **Accessibility:** Seven language explanations, PDF quote highlighting and clear review affordances are described; no axe/skip-link/contrast evidence found in reviewed sections.
8. **Efficiency:** Client PDF parsing, small repository claim (<500 KB), model fallback. No caching/lazy-loading or measured bundle evidence cited.
9. **Docs/evidence:** Extensive requirement matrix, architecture, limitations and test-by-feature table. Honest limits include one document at a time and no side-by-side contract comparison; analysis is not a lawyer substitute.
10. **Google services:** Gemini API. Hosting is Vercel; no other Google service confirmed.
11. **Git history:** 48 commits, 1 remote branch; first and latest commit 2026-09-27.
12. **PromptWars clue/red flags:** README quote: “Built for PromptWars: Virtual (Exclusive Edition) — Hack2Skill.” Legal outcomes and typical ranges are curated estimates; README discloses no streaming yet. No copied-code evidence identified.