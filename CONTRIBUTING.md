# Contributing

Thank you for helping improve the Prompt Wars Research & Build Playbook. Contributions should make the research more reproducible or the tooling more useful without overstating what the evidence establishes.

## Research changes

- Prefer official event, challenge, rules, leaderboard, and organizer sources. Add direct URLs and capture dates near the related claim.
- Keep each event, edition, round, and scoring system separate. Preserve exact displayed names, ranks, scores, ties, and score labels.
- Distinguish official results, participant-reported claims, repository facts, and analysis. Keep identity confidence separate from repository-to-submission confidence.
- Record unavailable evidence as unknown or not located; do not fill blanks with estimates or promote a repository lead to a verified submission without evidence.
- For repository analysis, record the repository, branch, pinned commit, inspected paths, and limitations. Competitor repositories are for static inspection only: do not install dependencies, execute, build, deploy, or modify them.
- Preserve existing findings and add a dated entry to `references/changelog.md` when research or skill guidance changes.

## Skill and application changes

- Keep the root `SKILL.md` concise enough to work as the skill entry point; put detailed evidence and procedures in its linked references.
- Check that skill metadata and local links remain valid with `node scripts/validate-skill.mjs`.
- For Score Lab changes, keep self-assessments clearly distinct from official scores and preserve the loopback-only, local-first behavior.
- Add or update tests for behavior changes and run `npm --prefix .\score-lab test` from the repository root.
- Do not add credentials, session data, local repository clones, or runtime state to commits.