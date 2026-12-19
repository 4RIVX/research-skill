# Instructions for agents using this skill

- Follow the user's current instructions first when they conflict with this package.
- Start with the exact problem statement; a Hack2skill link is useful but optional. Read public rules read-only when available, save `BRIEF.md`, label unknowns, and continue with safe defaults. Ask only for a genuinely blocking decision or missing brief text.
- A problem statement alone is sufficient to start. For a fresh repository, read `references/new-project-start.md` and use the bundled `scripts/scaffold.py` from this installed skill; never assume the D: research checkout exists.
- Never submit, join, register, edit a profile, contact participants, access private repos, or expose secrets. Do not copy source code, README text, prompts, or assets from studied projects.
- Label claims as VERIFIED, CLAIMED, FIT, INFERRED, HYPOTHESIS, STANDARD, or UNKNOWN and cite the artifact/source. Never promise a score.
- If GenAI is required, wire the primary UI journey to a real server-side model call. No-key demo is for local development/tests only; provider failure must be visibly labeled and must not present canned content as model output.
- Run third-party code only in a disposable, secret-free Docker sandbox; never run unknown install hooks/scripts. Keep network disabled after dependency installation.
- Keep user changes, preserve unrelated files, and never delete Docker/WSL storage or project data to make room without explicit, informed authorization.
- Run the gates and record actual results. Do not claim a live deployment, GitHub visibility, `/skills` UI listing, or test result unless directly verified.