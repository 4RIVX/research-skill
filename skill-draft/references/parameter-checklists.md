# Evidence-based parameter checklists

Repo counts refer to source-inspected projects, not independent score experiments. They establish observed patterns only; they do not prove that the evaluator rewards them. User-owned repositories were excluded.

## Problem Statement Alignment

- Map each requirement to a visible user outcome, implementation path, and test or evidence item. This mapping is explicit in AirWise, SmartStadium, Delta, Carbon-Twin, and EcoStep. **[VERIFIED_PATTERN; n=5 repos; score effect UNKNOWN]**
- Keep assumptions, sample data, missing provider data, and limitations explicit in the UI and docs. AirWise, Vayu, AirAlly, Wayfare, and Delta distinguish estimates/fallbacks or document limits. **[VERIFIED_PATTERN; n=5 repos; score effect UNKNOWN]**

## Security

- Validate data at each untrusted boundary and cap request size/rate where a server endpoint exists. Source examples include AirWise, AirAlly, Vayu, Delta, and Wayfare. **[VERIFIED_PATTERN; n=5 repos; score effect UNKNOWN]**
- Keep provider credentials server-side; compute authoritative domain values in deterministic code, not in generated model text. Direct examples include AirAlly, Vayu, Delta, EcoStep, and EcoPilot. **[VERIFIED_PATTERN; n=5 repos; score effect UNKNOWN]**

## Efficiency

- Measure real files, dependency counts, request behavior, and built payload before optimizing. Static measurements of 14 repos found source sizes from 2,758 to 16,453 nonblank lines; that range does not identify a score threshold. **[VERIFIED_MEASUREMENT; n=14 repos; score effect UNKNOWN]**
- Do not prescribe lazy loading or caching as universal score drivers: Vayu and Delta lazy-load selected routes/charts, while AirWise preloads many small modules. **[VERIFIED_CONTRAST; n=3 repos; no common score-separating rule]**

## Testing

- Put domain calculations in deterministic functions and test normal, boundary, missing-data, and invalid-input behavior. Examples include Carbon-Twin, EcoStep, Delta, AirWise, and Wayfare. **[VERIFIED_PATTERN_IN_SOURCE; n=5 repos; tests NOT_RUN]**
- Test request handlers and the primary workflow separately where a backend/UI exists; use fixtures rather than live model calls. Examples include Delta, AirWise, and Pranalika. **[VERIFIED_PATTERN_IN_SOURCE; n=3 repos; tests NOT_RUN]**
- Count test files separately from test cases and executed results; README totals remain claims until reproduced. **[VERIFIED_MEASUREMENT_POLICY; n=14 repos]**

## Accessibility

- Use semantic landmarks, a skip link, visible keyboard focus, and associated labels in the main workflow. Source examples include SmartStadium, Wayfare, EcoStep, AirAlly, and Pranalika. **[VERIFIED_PATTERN_IN_SOURCE; n=5 repos; conformance NOT_RUN]**
- Announce changing results/errors through text and status/live regions; do not make color the only status cue. Examples include SmartStadium, AirAlly, Wayfare, and Pranalika. **[VERIFIED_PATTERN_IN_SOURCE; n=4 repos; conformance NOT_RUN]**

## Basic Code Quality

- Use strict types, small cohesive functions, one clear structure, and remove dead code/leftovers. **[USER_DIRECTED; n=0 repo-derived rules; no CQ driver research]**

## Optional / weak ideas

- Add caching only with a freshness policy and visible provenance; only two of the sampled implementations were inspected deeply enough to compare this behavior. **[WEAK; n=2 repos]**
- Add route-level lazy loading for heavy noncritical views when a build measurement shows a benefit. **[WEAK; n=2 repos]**