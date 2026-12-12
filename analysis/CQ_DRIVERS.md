# Code Quality contrast — score signal vs repository observations

## Evidence boundary

- **VERIFIED:** own account captures report Code Quality 86 for `4RIVX/ArenaOS` and `4RIVX/OfferTrust`, 88 for `4RIVX/Carbon-Footprint-Tracker` and `eventCreator`, and 89 for `4RIVX/BreatheWise`. CQ was unchanged across the observed attempts for these repos. Sources: `data/own_repo_attempt_metrics.csv` and `PHASE_2_REPORT.md`.
- **CLAIMED:** Aditya Raj/LegalLens, Jayant T./Anubandh, and Vaishnavi Kamthe/ClauseGuard report CQ 100 in public LinkedIn posts. Author-linked repo evidence is recorded in `data/repos.csv`; Vaishnavi's linked repository is not currently fetchable by Git.
- **VERIFIED:** local README and source structures were inspected for some candidates; README/test counts and project claims remain **CLAIMED** unless measured by the fixed script or tests actually run.
- **UNKNOWN:** what code or metadata the evaluator reads, whether the same rubric implementation applies across editions, and why any CQ score was assigned. No evaluator rationale is present in the captured score pages.

## Observed contrasts

1. **Score stability despite revision — STRONG observation, UNKNOWN cause.** ArenaOS grew from 114 to 258 tracked files; OfferTrust from 81 to 113; BreatheWise from 73 to 133, with tests/config/docs added. CQ stayed 86, 86, and 89 respectively. This is evidence against claiming that visible repository growth alone moved CQ; it does not prove the evaluator used a cached score or ignored code.
2. **Small, cohesive project layout vs broad generated/artifact tree — WEAK.** ArenaOS's later tree includes a large `artifacts/` footprint while BreatheWise presents a smaller feature/domain layout. The source counts include generated content and repo states are not identical, so this is a reviewability hypothesis, not a score explanation.
3. **Types, lint, and CI presence — WEAK.** BreatheWise and OfferTrust have TypeScript/lint/CI configuration; ArenaOS has TypeScript/lint but lacks the same CI/docs setup in the snapshots. Yet CQ values differ only by 3 points and remain fixed across revisions. Different challenges prevent a controlled comparison.
4. **Tests are not a demonstrated CQ driver — WEAK.** BreatheWise's named test-file count increased from 8 to 32 and OfferTrust from 5 to 12 with CQ unchanged. These are file counts, not executed tests or evaluator-visible results.
5. **README-to-code traceability — UNKNOWN as an evaluator input.** AirWise, SmartStadium, and the legal repos have explicit requirement-to-code tables in README material; no evaluator feedback confirms that this increases CQ. Treat those tables as human-review aids, not score hacks.
6. **High-CQ legal examples vs lower-CQ owner repos — UNKNOWN causal separation.** The CQ-100 Exclusive records are self-reported, from a different event/challenge, and two repositories are unavailable or have not been independently measured. Sample size and event differences make causal ranking unjustified.

## Reviewer checklist (engineering judgment, not judge reverse-engineering)

- Separate domain logic from I/O and UI; make boundaries visible in filenames and imports. **[WEAK]**
- Validate at the boundary, return typed domain errors, and avoid swallowing provider/database failures. **[WEAK]**
- Keep shared types/schemas close to the data flow; avoid implicit `any` and unbounded model output. **[WEAK]**
- Test domain logic and negative cases; keep reported coverage tied to a recorded command output. **[WEAK]**
- Ensure documentation describes the actual source tree, not aspirational or copied claims. **[VERIFIED evidence rule]**

## Features ranked by separation signal

1. **Unchanged CQ across large diffs:** STRONG observed association; causal interpretation UNKNOWN.
2. **Coherent source organization / absence of generated clutter:** WEAK qualitative signal; not controlled.
3. **Explicit types, lint, and CI:** WEAK signal; present in both score bands.
4. **Test quantity/coverage:** UNKNOWN; counts were not executed consistently and did not correspond to CQ movement in own attempts.
5. **README richness / claimed advanced architecture:** UNKNOWN; no platform feedback or evaluator inspection data.

No feature is presented as a proven score driver. Same-challenge, same-event paired repos with verified scorecards and evaluator feedback are needed to raise confidence.

## Core-file reviewer samples (VERIFIED by direct source inspection; at least five files per reviewed repository)

These are code-review observations about the checked files, not score explanations. The public post scorecards remain **CLAIMED**.

### CQ-100 author-linked examples

- **Aditya Raj — LegalLens** (`pipeline/core/config.py`, `pipeline/core/http_client.py`, `pipeline/core/catalogue.py`, `pipeline/classification/keyword_classifier.py`, `tests/test_classifier.py`): Python ingestion/classification components use Pydantic configuration, a shared async HTTP client, a CSV catalogue with locks/atomic-write design, deterministic legal-domain rules, and pytest cases for normalization/classification boundaries. Names, type hints, and docstrings are descriptive. The transport helper catches broad exceptions during URL redaction and returns the original URL; the default robots-unknown policy is permissive. The 460-line HTTP helper and 564-line rule table concentrate substantial material. This sampled subsystem does not independently prove PromptWars attribution or explain a score.
- **Jayant T. — Anubandh** (`contracts/schema.ts`, `lib/normalize.ts`, `lib/ratelimit.ts`, `lib/session.ts`, `app/api/ask/route.ts`, `tests/normalize.test.ts`): Next/TypeScript architecture uses a shared Zod contract, source-offset mapping, signed HttpOnly session cookies, rate-limited routes, and deterministic citation-grounded answers. Errors use explicit response codes and typed pipeline errors. The rate limiter deliberately fails open on database failure and documents the availability tradeoff; the local fallback is per-process memory. `node:test` cases exercise whitespace/unicode/line-ending normalization, monotonic citation offsets, page boundaries, empty text, and paragraph indexing. These observations are not proof that the evaluator inspected those files.
- **Vaishnavi Kamthe — ClauseGuard:** no source files could be reviewed because the author-post repository URL returned GitHub “Repository not found” on clone. The link and reported CQ are preserved as a `C` lead, not a confirmed public checkout.

### CQ 86–89 account examples

- **4RIVX/BreatheWise** (`src/domain/schemas.ts`, `src/domain/protectionPlanner.ts`, `server/services/verifiedAirContextBuilder.ts`, `server/services/aiOrchestrator.ts`, `tests/unit/aiContext.test.ts`): Zod schemas bound household, location, provider, and model-output fields; a pure typed planner derives risk tiers and daily actions; server code filters stale/unusable stations and ranks by feed, distance, freshness, and pollutant coverage. The orchestrator returns typed provider/fallback metadata and classifies availability errors using text markers. The sampled tests cover prompt/input sanitization, JSON extraction, provider-error redaction, and nonce boundaries. No evaluator feedback is available.
- **4RIVX/OfferTrust** (`server/assistant.ts`, `server/geminiExtractor.ts`, `server/repositories/types.ts`, `src/shared/schemas.ts`, `tests/assistant.test.ts`): role-specific assistant guidance is deterministic; repository interfaces abstract storage; Zod schemas bound important input fields; PDF extraction redacts common direct identifiers and requests structured Gemini output with nulls for missing fields. The sampled tests use a fixed clock and fixture builders and cover empty offers plus stale/expiring consent boundaries. The sampled Gemini error return includes the provider error message, which warrants checking before displaying it to end users. Again, this is a code observation, not a verified score cause.

### Review coverage limitation

At least five core files were opened for each of the two fetchable CQ-100 examples and two of the six account repositories in the 86–89 group (six files for Anubandh, including a test module). The other four account repositories were measured statically but did not receive the requested five-file manual review; the three official Exclusive top-ten participants could not be enumerated, so their repositories could not be sampled. This is an explicit incomplete part of the requested comparison, not a negative finding about those repos.