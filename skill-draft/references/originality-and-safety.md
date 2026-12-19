# Originality, source hygiene, and safety

## Rules for studying public work

- Learn high-level design ideas and verification practices; do not copy source code, README prose, prompt wording, layouts, images, icons, CSS, tests, or other assets.
- Attribute public ideas/third-party libraries where required by their license. Check the actual license and source for each reference; absence of a license does not grant reuse rights.
- Do not contact authors or collect personal details. Use public repository/docs/posts only; do not access private repositories or request the friend's private skill.
- The friend's file names are idea prompts only. Do not inspect, request, clone, or reproduce that private skill.
- DeV at `https://github.com/Harsha-code-per/DeV` / `trydev.work` is optional and out of scope. Do not install it or run remote installers; the user-provided note says its Windows shell is not sandboxed. The skill must remain usable by Junie without DeV.

## Similarity check

Run the local read-only triage on an original project and a directory of authorized public reference checkouts:

```text
python scripts/originality-check.py <new-project> --reference-root <public-reference-checkouts> --threshold 0.22 --shingle-size 5 --top 3
```

The scanner tokenizes source and reports token-shingle Jaccard overlaps. It excludes generated/vendor/asset/doc trees; manually review any high-overlap project file against the indicated reference and rewrite the implementation in your own design. Boilerplate, types, test scaffolding, API contracts and framework patterns may produce false positives. A no-match result is **not proof** of originality, and a match is **not a plagiarism verdict**. Retain the output, scanner version, reference set names, date and reviewed decisions.

## Avoid accidental reuse

- Do not paste reference files into an LLM prompt asking for a rewrite; summarize ideas in your own words and implement from the brief.
- Use a distinct product name, information hierarchy, typography, palette, illustrations, data model and prompt design.
- Do not reuse private or scraped materials. Track any third-party code/assets and license in `THIRD_PARTY_NOTICES.md` if applicable.
- If a similarity alert appears, compare a coherent source region, identify whether it is generic scaffolding, then redesign the behavior rather than merely renaming variables.

## Safe research/testing

- Read public repos without running their code. If runtime examination is truly needed and authorized, use Docker with no credentials, `npm ci --ignore-scripts`, a time limit, then network off; never install unknown tools on the host.
- Do not use any API key in prompt logs, screenshots, public repositories or videos. Keep provider keys server-side, rotate exposed keys, and avoid sending personal household/health data unless essential and disclosed.
- The originality script reads source files only and never executes the compared projects.