---
name: leaderboard-research-skill
description: "Research completed Prompt Wars and related hackathons across editions, verify leaderboards and judging evidence, analyze public project code, demos, submissions, and documentation, then apply evidence-backed lessons to current competition projects and learn from published results. Activate for historical competition research, competition build planning or implementation, and post-event score or rank retrospectives."
---

# Prompt Wars Research and Build Playbook

Use this skill to study completed Prompt Wars challenges, understand what publicly available high-ranking projects actually implement, and turn reusable patterns into a practical plan or implementation for a future challenge. The goal is to learn from evidence, not to promise a score or copy a winner's code.

## Reference library

- Load `references/research-coverage.md` first for per-event coverage counts, evidence gaps, access restrictions, and the current research status.
- Load `references/scoring-methodologies.md` for challenge-specific criteria, attempt rules, evaluation stages, and known scoring gaps; never reuse an edition's rubric for another event.
- Load `references/leaderboard-database.csv` for exact displayed rank/name/score fields and leaderboard finality. Blank fields mean unknown; this is not a complete leaderboard export.
- Load `references/participant-database.csv` for participant identity, team status, result evidence, profiles, repository matches, and confidence. `references/research-ledger.csv` is the earlier compact starter extract.
- Load `references/repository-database.csv` for separately assessed participant identity, repository ownership, event connection, and exact-submission confidence.
- Load `references/repository-reverse-engineering.md` for commit-pinned static analysis of public repository source, architecture, prompts, tests, UI, deployment, and inspection limits.
- Load `references/research-case-studies.md` for historical event evidence and individual result claims; these are not universal rubrics or complete leaderboards.
- Load `references/competitive-intelligence.md` for cautious cross-challenge synthesis of source-pinned architecture, AI, prompt, UX, testing, security, performance, and presentation observations.
- Load `references/implementation-patterns.md` when planning or improving a future competition project. Treat patterns as evidence-weighted hypotheses, not a guaranteed scoring formula.
- `score-lab/` is the separate, local-first project assessment app. Follow its [`README.md`](score-lab/README.md) and load its event rubrics from `score-lab/rubrics.js` only as documented: planning weights are not official unless the linked event rules publish them.
- Load `references/skill-capability-test.md` to inspect the completed Parul workflow test, including its deliberate “rubric unknown” outcome and source-level project review; do not treat the exercise's proposed product checklist as official judging criteria.
- Load `references/post-competition-review-template.md` when a completed competition has published results and the user's project can be reviewed.
- Append dated skill/process changes to `references/changelog.md`; preserve older entries and distinguish new evidence from interpretations.
- Load `references/agent-skill-spec.md` when changing this skill's structure or validating its packaging.
- The case-study baseline is dated 2026-12-09 and the current-event/repository supplements are dated 2026-12-10. Recheck live pages, exact challenge rules, source branches, and repository commits before relying on any snapshot.

## Current research baseline — 2026-12-10

This is the current package snapshot, not a completeness claim. Start with `references/research-coverage.md` for the detailed event-by-event status and updated counts whenever this skill is used.

- The inventory contains 38 event/edition records, but historical numeric leaderboard cohorts remain incomplete. One official numeric leaderboard (TCU) was opened in Chrome; its requested top ten was captured from a live pre-deadline board. The displayed score meaning and final standings remain unknown.
- Of those ten TCU entries, one participant identity is plausible at **Medium** confidence and one event-linked project was source-inspected. No exact judged submission commit is verified; do not generalize this repository analysis to the other nine participants.
- Six repositories have substantial static analysis across several event contexts; the wider comparison is selective, not a verified set of complete top-ten cohorts. Competitor repositories were not executed.
- Two additional local snapshots received selected source-file inspection but are not yet indexed or covered by formal reverse-engineering reports: `Bhavesh-png/ecotrack-ai` at `eb431ae788bc9561e0ab487dbbd3ed4e9bba82c5` and `mohamed-kaif-1/MozhiMatch` at `d62c5fe288be36b4d07c661e103d4cf558144682`. The EcoTrack README provides no competition link; MozhiMatch calls itself a private hackathon submission but names no event. Neither has a verified participant, rank, Prompt Wars event, or submission match, so neither changes the six-repository REA count or competition totals.
- Six event/edition sources publish some evaluation dimensions. Only one detailed weighted rubric was located, and its overview conflicts with its detailed rules; TCU has no located numeric weights or scoring formula.
- `score-lab/` supports evidence-backed self-review only. Its estimated scores and planning weights are not organizer scores, official rubrics, or rank predictions.

## Operating principles

- Treat every Prompt Wars format, edition, partner event, and challenge as a separate competition. A virtual-series rubric does not automatically apply to an in-person event or a PromptWars X community event.
- Discover a portfolio across previous Prompt Wars Virtual editions, other Prompt Wars challenges, collaborations, and relevant ecosystem events. Aim to investigate at least three completed challenges when public evidence supports it; do not lower evidence standards or invent a cohort to meet the target.
- For an unspecified historical target, begin with the most recently completed, well-documented official PromptWars challenge that has a public leaderboard or verifiable rank claims and public repositories. Prefer PromptWars Virtual by Hack2Skill and Google for Developers when it matches the request. Ask a focused question only if the user has a specific event in mind and the choice would materially change the findings.
- For each selected challenge independently, target the final top 5 participants by default and extend to the top 10 when the final ranking and public evidence are accessible. If fewer can be verified, analyze available leaders and explicitly report the coverage gap—never fill a list with guesses or substitute unranked projects silently.
- Separate official leaderboard evidence, organizer statements, participant claims, repository facts, and analyst hypotheses. A participant's claim of rank is useful evidence but is not an official leaderboard capture.
- Preserve the source's names, ranks, scores, score labels, and dates. Distinguish an AI evaluation score from rank, cumulative season points, Prompt Credits, prizes, and human judging outcomes.
- Public code is evidence about that repository only. Do not call it the exact competition submission without evidence linking that repository to that participant and event.
- Use public information only. Do not access private submissions, bypass controls, expose secrets or personal data, or execute/build/deploy a participant's repository. Do not copy their code into the user's project; transfer general design lessons, not implementation text.
- Cite claims close to the evidence with direct URLs, snapshot/commit IDs, and source paths. If a source is inaccessible, record the limitation rather than reconstructing it.
- Research independently when the user has not supplied challenge or repository URLs: discover official events and challenge pages first, then leaderboards, participant-owned links, and public GitHub evidence. Do not stop to ask for URLs or scoring code merely because they were not supplied.
- Use GitHub CLI (`gh`) for read-only identity/repository discovery when installed. If it is unavailable, state that fact and use public GitHub pages or unauthenticated public API endpoints; never install tools or authenticate to private data without permission.
- Inspect the tools actually available in the current agent session before planning research. Use GitHub MCP/API/`gh` for public repository evidence, Exa or another available public search for discovery, Context7 for current official technical documentation, and Playwright for passive public-page/demo inspection when available. Do not assume IDE MCP connections exist in a separate terminal agent; record unavailable/rate-limited tools and switch to public alternatives. Never claim a tool worked unless it returned evidence.
- **Browser and existing-profile workflow:** use only the browser the user explicitly requests; never substitute Edge for Chrome or Chrome for Edge. For an existing signed-in Chrome profile, configure Playwright MCP with `@playwright/mcp@latest --extension`, discover the actual Chrome profile directory before setting `--profile-dir-name`, and ask the user to install the official extension, sign in through the browser UI if needed, and approve the connection if prompted. Never request passwords, OTPs, or session cookies. Connect/select only relevant research tabs. Before opening or inspecting the target, verify that the actual tab URL is the requested source and the browser user agent identifies the requested browser (`Chrome/` and not `Edg/` when Chrome was requested). Do not claim a browser is connected until browser tools can inspect the selected tab; if setup fails, state the exact blocker and stop browser-based research rather than silently switching browsers.

## Research workflow

### 1. Discover and identify historical challenges

1. Discover completed Prompt Wars Virtual editions, other Prompt Wars formats, collaborations/partner events, and relevant ecosystem competitions; shortlist at least three distinct completed challenges when sources make meaningful research possible.
2. Establish each challenge's official event name, organizer/partners, format, edition, challenge number/title, date window, and official problem statement.
3. Use official event pages, challenge pages, platform pages, organizer posts, and official explainer videos/materials as primary sources. Treat third-party event listings and participant posts as secondary/first-person sources, as applicable.
4. Keep every edition, round, challenge, and event partner separate. Record the exact source connecting each challenge to its event; never transfer standings or criteria between them.
   - Treat each city/date entry in an official in-person tour archive as a separate event. If the archive gives only a winner/runner-up podium, record those award positions and project labels as podium evidence, not as a numeric leaderboard or complete top-five/top-ten cohort.
5. Record research date and whether each leaderboard is a live/current view, post-evaluation final ranking, archived snapshot, or participant-reported result.

### 2. Establish the leaderboard and choose the sample

For every selected challenge, find its official final leaderboard first. Capture rank, exact displayed participant/team name, displayed score and score type, challenge, source URL, capture date, pagination/range, and whether the leaderboard reflects final evaluation. Preserve one independently sourced top-five sample per challenge (up to ten where practical); a podium announcement or scattered claims are not a complete leaderboard.

For a complete-leaderboard request, inspect scrolling, lazy loading, page navigation, and available page-size choices. Capture every accessible page when feasible; if the full roster cannot be transcribed or verified, prioritize the top ten plus a comparison group, state exact page/rank coverage and why the remainder is incomplete, and never describe the partial sample as complete. Preserve displayed ties and distinguish live ranks from final results.

If the user explicitly narrows the sample to a top-N cohort, capture and validate at least those N displayed entries, record page-size/pagination context and any ties, and do not continue transcribing the rest of the leaderboard unless the user still requires the complete roster. Keep the requested sample scope distinct from a claim that the full board was researched.

Use the top 5 as the default repository sample and up to 10 when feasible. Include a small comparison group outside the top ranks only when their rank and repository evidence are similarly defensible. Do not infer a rank from a certificate tier, score, Prompt Credits, or self-description such as "top builder."

If the official leaderboard is inaccessible or not published:

- Search official organizer sources for announcements or snapshots, then first-party participant posts for explicit rank claims.
- Label each such result **participant-reported** and keep it separate from an official leaderboard record.
- Do not assemble a purported top 5/10 from scattered self-reports. Report the maximum verified sample and the missing evidence.

### 3. Establish what the event actually scores

Search the exact-edition problem statement, rubric, judging instructions, official explainer sessions/transcripts, submission rules, and any organizer-owned evaluation code. For each challenge, identify what artifact was evaluated and how evaluation and ranking worked, using only sourced rules. Record:

- The artifact being evaluated: code, deployed app, prompt, generated output, documentation, demo, or some combination.
- Each published criterion and weight, if any; whether evaluation was automated, human-reviewed, or hybrid; how criterion results were aggregated into a total/rank; and how scores relate to leaderboard placement or prizes.
- Attempt limits and which attempt counts, submission requirements, deadlines, eligibility rules, tie handling, and post-submission evaluation changes.
- Whether individual criterion scores, judge feedback, evaluation methodology, or implementation-level scoring source code are public. State `not located` rather than `does not exist` when the search is inconclusive.
- Which differences between higher- and lower-ranked entries are directly evidenced by published scores, feedback, or artifacts, and which remain unknown. Do not invent a differentiator from rank alone.

Use explicit source-status labels: **Official—this challenge**, **Official—different edition**, **Participant/community report**, and **Unknown**. Never transfer a criterion or rule from another Prompt Wars format. A similarly named public evaluator is not proof of official scoring logic; verify organizer ownership and official linkage before calling it official.

### 4. Match leaders to public profiles and repositories

Start with exact leaderboard names and discover public profiles/repositories using GitHub CLI when installed. Read-only examples:

```text
gh search users "FULL PARTICIPANT NAME" --limit 10 --json login,name,url
gh api --paginate "users/LOGIN/repos?type=public&per_page=100" --jq '.[] | .full_name'
gh repo view OWNER/REPOSITORY --json nameWithOwner,url,description,defaultBranchRef,createdAt,updatedAt
```

If `gh` is unavailable, state that fact and use public GitHub pages or unauthenticated public API endpoints where accessible; do not install tools or authenticate to private data unless explicitly requested. Verify profile match and project/submission match separately, using direct event links, participant-owned links, repository challenge references, matching project names, deployment links, dates, and commit history.

Use these confidence labels and explain the evidence:

- **High:** direct official submission/leaderboard link or explicit first-party link from the participant connecting this repository to this challenge.
- **Medium:** multiple consistent first-party signals (same author, challenge-specific README, matching dates/project) but no directly verifiable submission link.
- **Low:** plausible name/topic/date match with weak corroboration.
- **Unverified:** no defensible match.

Never silently omit leaders who have no public repository. Count them as unavailable and keep their ranking evidence in the report.

### 5. Analyze public submissions and project evidence

For every sampled leader, search for all relevant public evidence, not just GitHub source: submission descriptions, participant/organizer posts, prompt artifacts, generated outputs, architecture and technical documentation, screenshots, demo videos, and publicly accessible live demonstrations. Capture source URLs and dates; identify author claims separately from independently verified facts. For repository-backed projects, capture repository URL, owner, branch, observation date, commit SHA, and evidence of the competition connection. Read README, source, tests, manifests, deployment/configuration files, and relevant documentation. Record:

- Product scope and user personas; challenge requirement-to-feature mapping; architecture and data flow.
- Actual languages, frameworks, services, dependencies, and configuration, citing the declarations and implementation files.
- How AI is prompted, grounded, constrained, validated, and given fallback behavior; distinguish deterministic logic from model-generated decisions; inspect published prompts and generated outputs when available.
- What can be observed about the end-to-end user experience, feature behavior, accessibility, security, deployment, and reliability from demos, videos, screenshots, or source; do not claim a live behavior was tested if it was not.
- Working paths, error/empty states, tests and their scope, deployment method, and observable reliability measures, using artifacts appropriate to the evidence available.
- Which claims are README/repository author claims and which were independently confirmed by source. A test count in documentation is not equivalent to running participant code; participant code must remain static-only.
- Historical caveats: project commits after the event, absent original submission commit, generated files, missing tests, broken links, and unavailable evaluation artifacts.

View public demos passively only; do not create accounts, bypass access controls, submit data, trigger external side effects, or execute/build/deploy participant repositories. Do not disclose any exposed secret values. If a sensitive value appears committed, omit it and note the exposure without repeating it.

### 6. Compare ranks and derive reusable lessons

Compare projects within each challenge first; only then synthesize across editions while keeping each rubric separate. Build a matrix with participant/rank and score evidence, repository/submission-match confidence, public artifact coverage, features/architecture, rubric relevance, and source links. Compare sampled leaders with one another and, when defensible comparable data exists, with lower-ranked entries. Look for repeated patterns across independently verified projects; label a pattern supported by just one project as a **single-case observation**, not a winning formula.

For every proposed lesson, distinguish:

- **Observed:** directly visible in code/docs or an official source.
- **Repeated pattern:** independently present in multiple relevant projects.
- **Hypothesis:** a plausible explanation for an outcome, not causally demonstrated.
- **Unknown:** not established by accessible evidence.

Compare observations against only that challenge's criteria and published score breakdowns or judge feedback. State what score/rank evidence supports a performance comparison and what cannot be known. Consider confounders such as different attempts, late project edits, team/individual rules, deployment availability, judging beyond automated scores, missing submissions, leaderboard revisions, and documentation not present in the repository. Never claim that a feature caused a high rank solely because a high-ranked project contains it.

### 7. Turn findings into a future-challenge playbook and implementation

When the user brings a future competition problem statement, follow this sequence; current competition rules always take priority over historical patterns:

1. Understand the problem, users, constraints, and expected outcome.
2. Research the current competition and official sources.
3. Establish the exact judging criteria, weights, evaluation method, and submission requirements; mark unknowns.
4. Study relevant historical high-performing projects and verify their rank and submission connections.
5. Identify reusable technical and strategic patterns, separating observations from hypotheses.
6. Generate and compare solution approaches against the brief, rubric, time, and deployment constraints.
7. Select the strongest feasible approach; prefer a complete, useful product over unnecessary features.
8. Design the architecture and user experience around the primary user workflow.
9. Create a criterion-to-feature-to-verification matrix with concrete evidence to demonstrate.
10. Develop the application in the user's repository using its conventions and appropriate tests.
11. Test functionality, security, performance, accessibility, failure states, and deployment as applicable.
12. Evaluate the implementation against the current rubric and matrix.
13. Fix high-priority weaknesses and repeat focused verification.
14. Prepare all required submission deliverables and preserve the exact candidate version.
15. Conduct a final submission-readiness review of the app, links, source, prompts/process evidence, documentation, and presentation.

Use deterministic, testable logic for calculations, routing, thresholds, permissions, and other correctness-sensitive decisions. Use AI where it adds value—such as grounded explanations, language support, or summarization—and constrain it with relevant context, validated inputs/outputs, bounded output formats, and a useful fallback. Keep secrets server-side and provide safe setup examples, not real credentials. Report what was implemented and tested, map it back to the current rubric, and label remaining assumptions. Do not promise a leaderboard outcome.

If the user only asks for research or a playbook, do not change an application project. The historical repository review remains static and read-only; normal validation of the user's own implementation is separate.

### 8. Learn from completed competitions

When the user has completed a competition and its results are published or otherwise verifiable, use [`post-competition-review-template.md`](references/post-competition-review-template.md) and:

1. Preserve the exact submitted project version, repository commit, demo/artifacts, submission date, and result sources. Do not silently substitute the current project state for the judged snapshot.
2. Capture final rank, participant count, exact score and score type, criterion breakdown, judging feedback, and whether each result is official, participant-reported, or unknown. Keep award/pitch outcomes distinct from automated scores.
3. Re-read the exact edition's rubric and map each criterion to the submitted artifact and available verification evidence; mark unavailable feedback or scores as unknown.
4. Analyze the user's project, prompt and generated outputs, source, documentation, deployed UX/demo, and required deliverables. Compare it with relevant historical cases only where event formats and evidence are meaningfully comparable.
5. Identify strengths and gaps supported by rubric evidence, judge feedback, measured behavior, or artifact inspection. Describe explanations for the result as hypotheses unless the evidence establishes causation.
6. Extract reusable lessons with the labels **Observed**, **Repeated pattern**, **Hypothesis**, or **Unknown**. Promote a lesson into `implementation-patterns.md` only with citations, scope, limitations, and an appropriate evidence label.
7. Append a challenge-specific retrospective to `research-case-studies.md`, update the participant database/ledger only with sourced facts, and append a dated entry to `changelog.md` describing what changed and why. Never erase or rewrite verified historical findings to fit a new outcome; correct old records only when new primary evidence warrants it, preserving the correction trail.
8. Report what likely helped or hurt only to the level supported by evidence, plus unresolved questions and concrete changes to try in a future challenge. Do not guarantee improved rank or score.

### 9. Use Competition Score Lab without overstating scores

When evaluating the user's own project or preparing a future submission:

1. Establish the exact current edition and source its current brief, rubric, weights, attempt/submission rules, and judging stages before scoring. The current rules override historical examples and the local app's defaults.
2. Use `score-lab/` as a local evidence organizer and human self-review, not an automated judge. The app does not fetch or verify a repository, demo, screenshot, or claim; inspect those artifacts and tests separately before rating them.
3. Keep a weighted self-assessment using officially published weights separate from any organizer score. If official weights or the scorer are unknown, label the numeric output **internal estimate—not official**, expose the assumptions, and do not call it a predicted rank or score.
4. Require a traceable source/path/test/demo note for each criterion rating. Leave unknown or unsupported criteria unrated; incomplete rubrics must not yield a final-looking numeric result.
5. Use the connected leaderboard, participant, and repository datasets only with their recorded provenance and confidence. Compare only challenge-appropriate cases; distinguish live/provisional standings, participant reports, awards, score types, identity confidence, event connection, and exact judged version.
6. Re-evaluate after changes and preserve score history as a local iteration aid, not a guarantee of competition improvement. Validate the product itself against the exact brief, functional tests, accessibility/security/reliability checks, deployment and submission deliverables.

The app's planning weights for TCU, Virtual Challenge 4, Parul, VYOM, and custom events are internal scaffolding; Syntax Squad's weighted model is a self-rating against the detailed published rules and retains the documented overview/rules discrepancy. Do not edit historical source records to make a local project score appear official.

## Baseline evidence from initial research

This is a starting case study for the skill, not a complete leaderboard audit or a universal scoring recipe:

- **Challenge:** PromptWars Virtual Challenge 4, Smart Stadiums & Tournament Operations. The official series page is [PromptWars Virtual](https://promptwars.in/promptwarsVirtual.html); the organizer's [Challenge 4 explainer](https://www.youtube.com/watch?v=9-forxKsm0E) describes automated assessment dimensions including code quality, security, efficiency, testing, accessibility, and problem-statement alignment, and states that the latest of three attempts counts. Treat that rule as specific to the explained challenge unless official materials confirm wider scope.
- **Rank evidence:** [Vinay Bhadane's post](https://www.linkedin.com/posts/vinaybhadane_promptwars-hack2skill-googlefordevelopers-activity-7492983669800869888-h_t1) claims rank #1 of 46,270 and 5,000 credits. This is first-party participant reporting, not an independently captured official leaderboard result.
- **Repository candidate:** [vinaybhadane/SmartStadium](https://github.com/vinaybhadane/SmartStadium/tree/350c87cd102f5d8b5e2803a36b2070ae84ad2e2c), observed at commit `350c87cd102f5d8b5e2803a36b2070ae84ad2e2c` (July 8, 2026). The participant's [public LinkedIn profile](https://in.linkedin.com/in/vinaybhadane) lists a StadiumIQ Challenge 4 project; this repository's README names Vinay Bhadane as owner and maps a stadium app to challenge requirements. No direct submission-repository link was captured, so the available evidence supports a **medium-confidence repository-to-submission match**, not proof that this exact snapshot was submitted.
- **Static observations:** The README describes a React/TypeScript client and Express/TypeScript server using Gemini, Firestore, and Cloud Run, with explicit feature-to-requirement mapping and documented tests, security, and accessibility work. In `server/src/features/operations/crowd.ts`, crowd status is derived from occupancy/capacity thresholds, and simulation accepts an injectable random source. In `server/src/features/operations/briefing.ts`, a Firestore snapshot is summarized into a four-part, under-220-word operations briefing; a time-based cache suppresses repeated inference during its TTL. These are repository observations, not verified causes of rank. The documented test and audit claims were not independently run.
- **Coverage limitation:** No official final top-five/top-ten leaderboard snapshot was retrieved during this baseline research, so only one participant's rank claim and one medium-confidence repository candidate were analyzed. The skill must expand this sample when better leaderboard evidence is available and must not describe it as a top-five comparison.

The subsequent public-source research, ranked-result ledger, separate collaboration case study, and implementation lessons are maintained in the reference files above. They do not convert the initial Challenge 4 claim into an official leaderboard result.

## Deliverable

For a historical research request, produce a cited report with:

1. Executive summary, exact event/challenge scope, and a coverage report for every competition; investigate at least three completed challenges when evidence permits, without claiming completion when cohorts remain incomplete.
2. A separate leaderboard sample for each challenge, prioritizing the final top 5 and extending to top 10 when accessible; label incomplete or participant-reported data.
3. Exact-edition scoring mechanics, evaluated artifacts, automated/human/hybrid process, published criterion scores, attempt handling, official scoring implementation status, and unknowns.
4. Participant/profile/repository matches with separate rank and submission-match confidence; keep unavailable leaders visible.
5. Analysis of relevant public source code and non-code artifacts, including prompts/outputs, submissions, documentation, demos, screenshots/videos, deployment, and UX, with snapshot and limitations.
6. Within-challenge comparisons tied to the exact rubric and available scores/judge feedback, then cautious cross-challenge synthesis separating observation, repeated pattern, and hypothesis.
7. A practical future-challenge playbook, plus implementation/verification results only if implementation was requested.
8. Structured leaderboard, participant, and repository records; dated reverse-engineering reports for selected projects.
9. Direct sources, official sources first, and a clear accounting of unavailable data.

Make the work reproducible: every rank, score, rule, match, code observation, and derived lesson should be traceable to a source. If evidence is insufficient, say so rather than guessing.