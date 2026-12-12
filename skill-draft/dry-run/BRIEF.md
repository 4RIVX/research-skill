# Dry run: PromptWars Virtual Challenge 6

**Brief source:** `evidence/rubric/pwvirtual-challenge6.md` (**VERIFIED source capture**).

Build an assistant for families and communities facing urban air pollution and winter smog. The captured brief calls for personalized lower-emission routines, indoor-air suggestions, sustainable alternatives, and explanations of the impact of recommendations.

## Starter decomposition

| Requirement | Dry-run scaffold behavior | Evidence status |
| --- | --- | --- |
| Personalized routine | Small pure function uses a demo household profile | Scaffold only; no real personalization data |
| Indoor-air suggestions | Returns a fixed, labeled demo suggestion | Demonstration, not medical guidance |
| Sustainable alternative | Returns one example commute option | Demonstration; impact not calculated |
| Explain impact | Clearly labels an example estimate as illustrative | No external data or validated factor |
| No-key demo | Static deterministic output | VERIFIED by source inspection; runtime not executed |

This is a skill dry-run scaffold, not a finished submission or a score claim. It deliberately omits live telemetry, model calls, deployment, and clinical claims.