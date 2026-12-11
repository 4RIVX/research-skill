# Harsha-code-per/promptwars-exclusive (LexiGuard AI)

1. **Leaderboard context:** Harshavardhan K, Challenge 9 **97.25** and Challenge 10 **97.37**. This C candidate is a legal-assistance project; neither score applies to it.
2. **Stack and layout:** React 19/Vite/strict TypeScript frontend, Express/Node backend, PostgreSQL 16/pgvector/PLpgSQL, Docker Compose, Vercel. Frontend components/services/data, backend modules/DB/migrations/routes are separated.
3. **AI:** Gemini cascade for embeddings, analysis and counter-drafts; 32 curated benchmark clauses are retrieved before semantic comparison. Client PII redaction, structured output validation, quote checks and model fallback are claimed; legal disclaimer is pervasive.
4. **Tests:** README claims **89 tests / 14 suites**: 45 Vitest frontend + 44 Jest backend. It describes sample-contract pipeline integration tests, but no real-browser e2e or coverage percentage/config; not run here.
5. **Automation and types:** Strict TypeScript; root npm workspaces; README CI/test badges. No formatter/CI job details independently verified.
6. **Security:** Client PII scrubbing, server/edge key proxy, ephemeral user key handling, parameterized SQL, boundary validation and no third-party retention are claimed. No `SECURITY.md` status identified; ensure secret removal and upload limits in deployed paths.
7. **Accessibility:** README claims semantic regions, ARIA, non-color risk icons, speech synthesis and keyboard navigation. Vitest accessibility suite listed; no axe/Lighthouse claim in excerpt.
8. **Efficiency:** HNSW retrieval filters before LLM calls; in-memory/local cache and Gemini cascade claimed to reduce latency/token use. Reported 65% savings are unverified.
9. **Docs/evidence:** Detailed problem mapping, pipeline, 32 benchmark clauses, safeguards and test suite breakdown; strongly caveats that output is informational, not legal advice. High-level legal accuracy claims require expert review.
10. **Google services:** Gemini 3.x/2.5 models and `text-embedding-004`; no Google Cloud hosting claim (Vercel/Compose).
11. **Git history:** 13 commits, 1 remote branch; first and latest commit 2026-09-15.
12. **PromptWars clue/red flags:** README calls it “official ‘AI for Legal Assistance & Access’ challenge,” but does not name PromptWars/Hack2Skill. The repo slug alone suggests an Exclusive event; keep it C, not a confirmed qualifying submission. 89 passing tests are author-reported.