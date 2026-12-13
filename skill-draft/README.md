# PromptWars 97 skill

Standalone skill package for turning a PromptWars problem statement into a small, evidence-mapped project. Start with `SKILL.md`; it links only to files inside this folder.

- `references/`: parameter recipes, evidence boundaries, and a submission checklist.
- `template/`: runnable TypeScript/API starter with no-key behavior and quality gates.
- `scripts/`: package verifier and static GitHub submission preflight; neither executes project code.

Run `python scripts/verify-package.py` from this folder to check required files, internal links, frontmatter size, test inventory, and lockfile consistency.

The score target is aspirational, not a prediction. No external repo source code or README prose is included.