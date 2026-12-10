# Agent Skills packaging checklist

Follow the current [official Agent Skills specification](https://agentskills.io/specification) when changing this project.

- A skill is a directory containing at least `SKILL.md`; optional support files may live in `references/`, `scripts/`, or `assets/`.
- `SKILL.md` begins with YAML frontmatter. `name` and `description` are required.
- `name` is 1–64 characters, lowercase letters/digits/hyphens, with no leading/trailing hyphen or consecutive hyphens; it must match the skill directory name. This repository's root package directory and current skill name are both `leaderboard-research-skill`.
- `description` is 1–1,024 characters and describes both what the skill does and when it should activate; check it against the actual task scope after edits.
- Optional metadata is specification-defined; add client-specific fields only when needed. Do not claim optional tool permissions guarantee support across clients.
- Keep the main instructions concise (the specification recommends fewer than 500 lines) and put detailed research evidence/templates in one-level-deep support references for progressive disclosure.
- Use relative paths from `SKILL.md` to reference files, and avoid chains of references that require many reads.
- Validate frontmatter, naming, links, activation wording, and that every referenced supporting file exists after edits. Use the specification's `skills-ref validate` tool when it is already available; do not install dependencies just for this documentation change unless the user asks.
- Keep `score-lab/` as a separate application directory rather than a second skill. When its assessment logic changes, run its local Node tests and exercise the browser workflow; its evaluation output must remain distinct from the skill's sourced historical records.
- For a workflow capability change, test the existing skill against a completed, publicly evidenced event and record both the useful output and the unknowns in `references/skill-capability-test.md`.

This checklist is a summary, not a replacement for the live specification. Recheck the official page when upgrading the package or changing frontmatter conventions.