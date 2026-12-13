# Experiment Lab — education-track brief prototype

**Brief source:** [PromptWar × 7Blocks official event page](https://events.7block.in/events/promptwars-2026): “Help students move from memorizing concepts to understanding them by experimenting and seeing results.”

This no-key prototype focuses on one explainable experiment: change a line's slope or intercept and observe its graph and example output. It uses no AI, external data, or third-party dependencies.

| Requirement | Behavior | Implementation | Verification |
| --- | --- | --- | --- |
| Learn by experimenting | Change one variable and see the plotted line change | `src/domain.mjs`, `public/app.js` | `test/domain.test.mjs` |
| See results | Show five computed points and `y` for `x=2` | `src/domain.mjs`, `public/index.html` | `test/domain.test.mjs` |
| Understand rather than memorize | Explain whether the line rises, falls, or stays level | `src/domain.mjs` | `test/domain.test.mjs` |

Run with `npm start` and open `http://127.0.0.1:4176`; run tests with `npm test`. The graph is a mathematical simulation, not observed physical data. No blind-score comparison is claimed.