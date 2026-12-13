# Farm Share — agriculture-track brief prototype

**Brief source:** [PromptWar × 7Blocks official event page](https://events.7block.in/events/promptwars-2026): “Make essential farming equipment easier and more affordable to access within a local community.”

This no-key prototype illustrates a shared-cost calculator for three fictional equipment options. It does not claim to find real suppliers, prices, equipment, safety requirements, or current availability.

| Requirement | Behavior | Implementation | Verification |
| --- | --- | --- | --- |
| Easier access | Browse sample equipment options | `src/data.mjs`, `public/app.js` | Source review |
| More affordable access | Estimate equal per-household daily share | `src/domain.mjs` | `test/domain.test.mjs` |
| Community-local framing | Choose household group size; show local confirmation caveats | `public/index.html`, `public/app.js` | Manual source review |

Run with `npm start` and open `http://127.0.0.1:4177`; run tests with `npm test`. No API key, account, network call, or third-party dependency is needed.