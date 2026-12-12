# Requirements-to-evidence table

| Requirement | Implementation | Verification | Status |
| --- | --- | --- | --- |
| Empty input gives a useful response | `src/main.ts` | `src/main.test.ts` | Implemented; test must be run |
| A question gets deterministic demo guidance | `src/main.ts` | `src/main.test.ts` | Implemented; test must be run |
| Main control has a label and output is announced | `index.html` | `e2e/a11y.spec.ts` | Implemented; axe/browser run must be recorded |
| Project-specific brief requirements | Not defined | Add tests after selecting the challenge | Unknown |