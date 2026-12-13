# Recipe — Accessibility

Semantic controls and keyboard/status support recur in the reviewed projects. Automated accessibility tests catch some issues; they do not establish full WCAG conformance.

## What the repos do

- **AirWise:** `public/index.html` has a skip link, main landmark, labeled city form, and accessible city controls; README describes tab keyboard patterns and text labels alongside colors.
- **AirAlly:** `tests/accessibility.test.ts` checks document language, skip link, landmarks, labels, fieldsets, roles/live regions, focus styling, reduced motion, and forced-colors CSS.
- **Wayfare:** `src/app/layout.tsx`, `src/middleware.ts`, and `e2e/smoke.spec.ts` provide a semantic shell and automated axe checks on the demo route.
- **Vayu:** `src/components/AppShell.tsx` has a skip link, `aria-current`, menu focus/return behavior, and live status; `src/index.css` has visible focus and reduced-motion/skip-link rules. The inspected stylesheet includes 43px nav controls and a 38px menu control, so it does not meet a blanket 44px target practice.
- **EcoStep:** `frontend/src/App.tsx` includes skip navigation and landmarks; `CalculatorForm.tsx` uses labels, fieldsets, legends, and bounded controls.
- **SmartStadium:** README describes labeled controls, keyboard traversal, status text, and axe/Lighthouse review; those audit claims were not rerun here.

## MUST checklist

- Use one `header`, named `nav` landmarks when needed, one `main`, ordered headings, and a visible-on-focus skip link.
- Associate every input with a programmatic label; group related controls with `fieldset`/`legend`; expose instructions and validation with `aria-describedby` and `aria-invalid` where appropriate.
- Preserve visible keyboard focus; implement logical tab order, Escape/return focus for dialogs/menus, and keyboard alternatives for drag/touch interactions.
- Announce async progress/results with restrained `role="status"`/`aria-live="polite"`; use `role="alert"` for blocking errors. Do not announce every decorative update.
- Never encode meaning only with color; combine text, icon/shape, and color. Verify text contrast (WCAG AA: 4.5:1 normal text, 3:1 large text), zoom/reflow, and focus visibility.
- Respect `prefers-reduced-motion`; do not autoplay consequential animation; make charts/data have a textual equivalent.
- Aim for at least 44×44 CSS-pixel interactive targets when practical. This corresponds to WCAG 2.2 SC 2.5.5 Target Size (Enhanced, Level AAA); SC 2.5.8 AA minimum is 24×24 CSS px with exceptions. Do not mislabel 44px as the AA minimum.
- Add Playwright + axe to the primary route and critical result state; manually test keyboard-only and at least one screen reader/browser combination before claiming conformance.

## Original markup and test sketch

```html
<a class="skip-link" href="#main">Skip to main content</a>
<header><h1>Challenge app</h1></header>
<main id="main">
  <form>
    <label for="question">Describe what you need</label>
    <textarea id="question" aria-describedby="question-help"></textarea>
    <p id="question-help">Use up to 500 characters.</p>
    <button type="submit">Get a plan</button>
  </form>
  <p role="status" aria-live="polite"></p>
</main>
```

```ts
const audit = await new AxeBuilder({ page })
  .withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"])
  .analyze();
expect(audit.violations).toEqual([]);
```

`STANDARD` references: [W3C WCAG 2.2 SC 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) (AA, 24px minimum with exceptions) and [SC 2.5.5](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html) (AAA, 44px enhanced target). `OBSERVED`: skip/label/focus/status patterns appear in ≥5 reviewed trees. Axe pass is not certification.