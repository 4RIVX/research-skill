export interface HouseholdDemo {
  hasChildren: boolean;
  usesPublicTransit: boolean;
}

export function makeDemoPlan(household: HouseholdDemo): string[] {
  const routine = household.hasChildren
    ? "Demo: choose an indoor activity during a poor-air period."
    : "Demo: check local air guidance before outdoor exercise.";
  const commute = household.usesPublicTransit
    ? "Demo: keep the current transit choice; no measured impact is claimed."
    : "Demo: consider a lower-emission commute if practical; no measured impact is claimed.";
  return [routine, "Demo: ventilate when outdoor conditions are suitable.", commute];
}