# Recipe — Problem Statement Alignment

Evidence means the source was inspected; README/performance claims remain claims. Repeated maps make evidence easier to inspect; they are not a proven score lever.

## What the repos do

- **SmartStadium:** `README.md` has an R1–R8 requirement/feature/interactive-view table. `client/src/features/home/HomePage.tsx` opens with two audiences and two direct actions: Match Guide and Command Hub.
- **AirWise:** `README.md` maps challenge requirements to domain paths and includes an evidence-by-criterion table. `public/index.html` starts with the family smog problem, city search, location action, and popular-city demo inputs.
- **Delta:** `README.md` maps feature IDs to the locked scope and code; `src/app/page.tsx` presents Understand / Track / Reduce with direct links to start and methodology.
- **EcoStep:** `README.md` states three user pillars and architecture; `frontend/src/components/CalculatorForm.tsx` turns the inputs into labeled, grouped form sections.
- **Wayfare:** `README.md` makes one access-first fan persona explicit, includes a short demo path, and has a problem-alignment/quality map. `src/core/planner.ts` composes the calculated route and matching directions.
- **Carbon-Twin:** `README.md` states persona and a five-question journey; `src/app/HomeClient.tsx` routes through quiz, reveal, replay, and dashboard. Its inspected README sections do not show the same explicit requirement-to-code/test table as AirWise or SmartStadium.
- **AirAlly:** `README.md` outlines the intended smog-to-household-plan flow; `app/page.tsx` begins with three steps and collects a profile before showing telemetry and a plan.
- **Vayu:** `README.md` presents priority action, data provenance, and behavior by page; `src/pages/Dashboard.tsx` puts a priority headline/reason before supporting data cards.

## MUST recipe

1. Quote/paraphrase each brief statement into one atomic row; never merge distinct acceptance criteria.
2. Link each row to a persona outcome, input, visible UI state, deterministic decision/data source, code module, acceptance test, and evidence artifact.
3. Choose demo data that exercises the dominant normal case, at least one boundary, and a missing/stale-data state. Label synthetic/sample/demo values in the UI.
4. Make the first screen immediately demonstrate the exact problem and offer the primary action; avoid a generic landing page with no working path.
5. README order: one-line outcome/demo label, brief-to-code map, live/demo instructions, architecture/data provenance, tests/gates with observed results, limitations/assumptions, services/deployment.

## Original requirement-map template

```ts
type EvidenceState = "VERIFIED" | "CLAIMED" | "UNKNOWN";

type RequirementRow = {
  id: string;
  briefText: string;
  userOutcome: string;
  visibleBehavior: string;
  dataSource: string;
  implementation: string;
  acceptanceTest: string;
  evidence: EvidenceState;
};

const requirements: RequirementRow[] = [
  {
    id: "R1",
    briefText: "<atomic statement from the active brief>",
    userOutcome: "<what the user can accomplish>",
    visibleBehavior: "<screen and observable result>",
    dataSource: "<source, or clearly labeled synthetic demo>",
    implementation: "src/domain/<feature>.ts",
    acceptanceTest: "tests/<feature>.test.ts",
    evidence: "UNKNOWN",
  },
];
```

## Gaps and evidence boundary

Carbon-Twin’s reviewed README is feature-rich but does not expose a comparably explicit requirement-to-code/test map in the inspected sections; the gap is reviewer traceability, not proof of poor alignment or a lower score. Some claims such as AirWise measured stations and SmartStadium production-grade operations are README statements; confirm their behavior before labeling them verified. `OBSERVED: 5+` for explicit maps/equivalents across AirWise, SmartStadium, Delta, EcoStep, Wayfare; score effect `UNKNOWN`.