# Phase 0 report — Hack2skill ground truth

**Status: INCOMPLETE.** This report stops at Phase 0 as requested; it does not begin Phase 1.

## What was captured

- **PromptWars Virtual public briefs:** Captured the official text and visible status for Challenges 01–06 in `evidence/rubric/promptwars-virtual-official-briefs.md`. Saved two screenshots: `evidence/rubric/promptwars-challenge01.png` and `evidence/rubric/promptwars-challenge06.png`.
- **Visible evaluator rubric:** Captured six criteria and qualitative impact tiers from a logged-in Challenge 5 submission page in `evidence/rubric/pwvirtual-challenge5.md`: Code Quality (High), Security (Medium), Efficiency (Medium), Testing (Low), Accessibility (Low), Problem Statement Alignment (High). No numeric weights were shown. Evaluator feedback/justification was not visible.
- **Official-page rule conflicts:** Recorded FAQ and dashboard statements in `evidence/rubric/promptwars-virtual-official-briefs.md`. The FAQ says weekly Friday releases and requires Google Antigravity; the page body says every two weeks on Monday and permits any AI tool. The FAQ asks for a blog/article narrative while account forms ask for a LinkedIn post. These conflicts remain unresolved.
- **Virtual leaderboard sample:** `data/leaderboard.csv` has 60 VERIFIED rows: the first 10 displayed rows for each of Challenges 1–6, captured 2026-12-12. Ties and displayed capitalization are preserved. `evidence/rubric/leaderboard-capture.md` documents the pagination/top-400 conflict and exclusions.
- **Account submissions:** `evidence/rubric/pwvirtual-submission-inventory.md` records all nine entries in the account’s Virtual Past list. Direct result pages were checked for each; empty/unscored submissions are identified rather than treated as zero scores.
- **Own score data:** `data/subscores.csv` has 14 VERIFIED scored attempt rows across Virtual Challenges 3–6, OfferTrust/Codex Monarch, and CivicResolve/GDG on-Campus, plus one CLAIMED LifeBridge row from the task context. Each scored row includes all six sub-scores. No written per-criterion feedback was visible. The LifeBridge attempt, event, selected challenge, date, and evaluator source remain unknown.
- **Separate event evidence:** OfferTrust is directly tied to `OfferTrust – A Transparent and Verified Recruitment Offer Portal` by its selected challenge value. CivicResolve’s score is verified, but the selector is blank and the challenge name appeared only as an option. Sphoorthy’s form was empty. These details are in `evidence/rubric/promptwars-codex-monarch-offertrust.md`, `promptwars-gdgoncampus-civicresolve.md`, and `promptwars-sphoorthy-ai-scam-shield.md`.

## Verified vs. claimed

- **VERIFIED:** 60 first-page leaderboard rows; 14 evaluator-scored attempt records; 6 criterion scores for each scored attempt; OfferTrust’s selected challenge; Challenge 6’s selected virtual challenge; empty/no-result states noted in the evidence files.
- **CLAIMED:** LifeBridge’s 96.81 and sub-scores, supplied in the task context. The public repo exists, but it does not verify the evaluator score or event attribution.
- **Not visible:** Numeric rubric weights, written evaluator rationales, sub-scores for other participants, score breakdowns for Virtual Challenges 1–2 and the Instagram Reels records, and any Hack2skill record titled LifeBridge.

## Count validation

Validated by parsing the CSV files with PowerShell `Import-Csv`:

- `leaderboard.csv`: 60 data rows, 6 distinct challenges, 0 missing required fields.
- `subscores.csv`: 15 data rows (14 VERIFIED, 1 CLAIMED), 4 distinct events, 0 duplicate event/challenge/attempt keys, 0 missing score fields.
- `evidence/rubric/`: 15 top-level files at validation time; only two `.png` screenshots were persisted (the public Challenge 01 and Challenge 06 pages).

## Incomplete requirements and why

- The requested **full leaderboards** are not captured: only page 1 (10 rows) for each Virtual Challenge 1–6 is in the CSV. Remaining pages were not bulk-extracted because the plan explicitly forbids bulk scraping; a human-paced full capture is still needed. Challenge 7 showed “will be live soon.” The site’s “top 400” notice conflicts with the Challenge 6 paginator showing 6,041 pages of 10.
- Official criteria, attempt limits/which attempt counts, submission fields, dates, size/branch limits, and event FAQ text are not yet documented for every reachable PromptWars initiative. In particular, partner events visible in the account initiative list (including Hoollow, NEXORA, 7Blocks, Syntax Squad, Technical Community University, GDG, Codex Monarch, Sphoorthy, and Echo Engineer’s AI VIBEATHON) need event-by-event capture. Existing evidence covers only selected submission pages, not complete rules for all those events.
- The saved evidence folder does **not** contain a leaderboard screenshot or persisted evaluator screenshots for each user attempt. Browser screenshot calls failed or saved outside the project workspace; the direct observations were transcribed to Markdown/CSV instead. The two public brief screenshots are present.
- The selected challenge value is blank on the Virtual Challenge 3–5 submission forms and on CivicResolve. Their titles/project names support a likely match, but do not prove the selected vertical. Do not use those entries in challenge-specific analysis as confirmed matches until the platform or another direct source resolves the association.
- No evaluator details for OfferTrust or LifeBridge were found in the PromptWars Virtual Past list. OfferTrust was found in the separate Codex Monarch event. LifeBridge remains user-reported only.

**Phase 0 completion gate is therefore not met.** No Phase 1 data harvesting has started. Continue Phase 0 by completing human-paced leaderboard pagination, capturing the remaining event rules/briefs, and obtaining direct LifeBridge evaluator evidence if it exists.