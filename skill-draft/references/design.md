# Original design recipe

Build an original visual system around the selected user's task. Borrow accessibility and information-hierarchy ideas, not a studied repository's copy, palette, composition, wording, or assets.

## Tokens and type

Start with a small, named token set and verify actual rendered contrast with a contrast checker.

```css
:root {
  color-scheme: light;
  --page: #f5f8f6;
  --surface: #ffffff;
  --ink: #172923;
  --muted: #4a6158;
  --brand: #145c49;
  --brand-ink: #ffffff;
  --accent: #c76124;
  --focus: #155eef;
  --danger: #a32121;
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 0.75rem;
  --space-4: 1rem;
  --space-6: 1.5rem;
  --space-8: 2rem;
  --radius-card: 1rem;
  --content-max: 72rem;
}
```

These are starter values, **not contrast-certified**. Check each text/background and focus/status pairing; adjust the values before release. Use a short type scale (body, small, h1, h2, h3), readable line lengths, and system fonts unless a licensed font clearly improves usability. Don't load large font families for decoration.

## First-screen hierarchy

1. Brief-specific title and plain-language user outcome.
2. One primary action/input with a concrete example and validation hint.
3. Data source/status or demo label, visible before the user trusts the result.
4. Result skeleton/empty state that previews the actual value the user will receive.
5. Clear limitation, source/freshness, and next step.

## Responsive layout

- Start from a 320 CSS-pixel viewport; stack forms/results on small screens.
- Use one column for primary forms, then a constrained reading column; do not require horizontal scrolling except for an explicitly labeled chart with a table alternative.
- Keep interactive targets at least 44×44 CSS pixels where feasible; avoid tightly packed icon-only controls.
- Preserve order and meaning when cards stack; don't hide critical data on mobile.
- Respect `prefers-reduced-motion`; no essential motion or auto-advancing content.

## States and accessibility

- Use semantic `header`, `nav`, `main`, `section`, and `footer` landmarks; provide a visible-on-focus skip link.
- Give each form control a persistent visible label, unit/help text, and field-level error. Place focus on invalid input or an error summary.
- Use `aria-live="polite"` for async status, `role="alert"` sparingly for actionable failures, and meaningful button/link text.
- Include loading, empty, stale, no-key demo, offline, timeout, rate-limited, malformed-output, and service-unavailable states.
- Distinguish states by text/icon as well as color; show focus rings; confirm full keyboard operation.
- Test contrast, zoom, keyboard, reduced motion, narrow viewport, and automated axe on actual routes.

## Visual evidence checklist

- First-screen screenshot is clear at desktop and mobile widths (capture only with user permission where needed).
- The visible scenario is deterministic and matches the README/demo.
- A user can understand source, units, freshness and limitations without opening DevTools.
- No placeholder icons, lorem ipsum, fake numbers, or unfinished navigation remain.