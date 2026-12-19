# Local judge-pack checks

Run the checks from the installed skill directory (or its source copy):

```text
python scripts/parse_judge_report.py <report.txt>
python scripts/wiring-check.py <project>
python scripts/proxy_judge.py <project> --brief <BRIEF.md>
python scripts/post-deploy-check.py <https-live-url>
python scripts/repo_metrics.py <project>
python scripts/cq_audit.py <project>
```

- `parse_judge_report.py` checks the report shape and recomputes its weighted arithmetic; it does not authenticate the source.
- `wiring-check.py` is a static heuristic for route reachability and model-client wiring. Read its findings; a pass is not a proof of runtime behavior.
- `proxy_judge.py` inventories evidence/gaps without executing the target project or assigning a predicted score. Use `references/judge-prompt.md` for a file-cited human/agent review.
- `post-deploy-check.py` makes only bounded GET requests to the URL supplied by the user. It checks status, timing, and selected headers; it cannot prove real-user/mobile access, provider-key correctness, uptime over multiple days, or the absence of a login wall in every flow.
- `repo_metrics.py` inventories local files, tests, direct manifest dependency names, docs, and local Git history. `cq_audit.py` flags static review leads such as long Python functions, loose TypeScript typing, and TODOs. Neither executes the target, infers GitHub push metadata, or gives a Code Quality score.
- The pre-submit gate performs remote GitHub checks; do not run it unless network access and the target repo are authorized.

All checks are read-only with respect to the target project. Script results are evidence only for the checks actually performed.