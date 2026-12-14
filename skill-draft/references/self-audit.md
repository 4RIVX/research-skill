# Self-audit checklist

## Code Quality

- [ ] Strict types are enabled where the stack supports them.
- [ ] Functions have one clear responsibility and manageable size.
- [ ] One understandable project structure is used; dead code and generated leftovers are removed.

## Security

- [ ] Secrets stay server-side and are absent from the repository and browser bundle.
- [ ] Inputs, request bodies, provider outputs, and errors are bounded and validated.
- [ ] Security headers/CSP, rate limits, safe errors, and `SECURITY.md` match the deployed app.

## Efficiency

- [ ] Bundle/output size and production build are measured.
- [ ] Network calls, caching, freshness, images, fonts, and dependencies are reviewed.
- [ ] Lazy loading or caching is used only when measured and behavior remains clear.

## Testing

- [ ] Tests cover valid, invalid, boundary, failure, and no-key/fallback paths.
- [ ] The primary user journey and API status/error behavior are tested.
- [ ] CI, coverage thresholds, build, and dependency audit results are recorded honestly.

## Accessibility

- [ ] Landmarks, headings, labels, keyboard access, focus, and status/live regions are checked.
- [ ] Contrast, reduced motion, touch targets, responsive layout, and charts are reviewed.
- [ ] Automated axe results and a manual keyboard check are recorded with limitations.

## Problem Statement Alignment

- [ ] Every atomic requirement maps to a visible behavior, implementation, demo input, and acceptance test.
- [ ] The first screen and README state the challenge-specific user outcome and main action.
- [ ] Data source, units, freshness, assumptions, and limitations are visible; no unimplemented requirement is implied complete.

## Manual round

- [ ] The public deployed URL works from a signed-out session with the final commit.
- [ ] Required deployment/GenAI descriptions are specific, accurate, and within field limits.
- [ ] The demo video shows the real live flow, is accessible/captioned, and its link opens publicly.
- [ ] The LinkedIn post is original, linked correctly, and contains only supportable claims.
- [ ] The originality scanner was run against the public reference corpus; every high-overlap result was reviewed.