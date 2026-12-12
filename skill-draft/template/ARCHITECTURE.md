# Architecture

- `index.html` provides semantic landmarks and labeled controls.
- `src/main.ts` implements a no-key deterministic demo response.
- `src/main.test.ts` verifies blank-input and normal-input behavior.
- Replace the demo with a brief-specific domain module, an explicit API boundary, and typed validation; keep the UI independent from provider details.

**Evidence:** this describes the files in the starter (**VERIFIED by inspection**). Future architecture decisions are **INFERRED** until implemented and tested.