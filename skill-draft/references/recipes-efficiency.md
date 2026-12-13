# Recipe — Efficiency

The eight implementations use different stacks; no one optimization is established as a score separator. Measure first, optimize the actual bottleneck, and retain correctness/provenance.

## What the repos do

- **SmartStadium:** `client/src/App.tsx` lazy-loads feature pages; `server/src/lib/ttl-cache.ts` and app middleware support bounded cache/compression patterns. Bundle-size figures in `README.md` are claims, not reproduced measurements.
- **AirWise:** `src/services/` separates data retrieval from pure domain logic; `README.md` describes coalesced TTL/LRU feed caching and a small UI, but its bundle-size claim was not rebuilt here.
- **Vayu:** `src/App.tsx` lazy-loads secondary routes and provides a status fallback; README notes client fetch/cache/stale handling. Its large CSS file shows why asset budgets need to be measured, not inferred from architecture labels.
- **Carbon-Twin:** `src/app/HomeClient.tsx` uses dynamic imports for noninitial panels and `LazyMotion`.
- **Delta:** `next.config.ts` optimizes chart package imports; `README.md` describes lazy charts on protected screens. Treat the latter as a claim until measured.
- **EcoStep and AirAlly:** reviewed app entry points eagerly import several features/components; no explicit route-level split was observed in those entry-point files. This is a scoped observation, not a whole-app finding.
- **Wayfare:** the reviewed CI and route design emphasize deterministic output; no common asset-cache policy was observed in the inspected source paths.

## MUST checklist

- Record production bundle size (raw and compressed), initial-route JS/CSS, image/font bytes, request count, and at least one representative load-time measure before optimizing.
- Lazy-load large, noninitial routes/charts only when the measured initial path benefits. Give loading states an accessible status and verify direct navigation/deep links.
- Cache only data whose freshness and privacy policy are explicit. Use a bounded TTL/size, coalesce duplicate requests, expose `as-of`/stale state, and never put user-specific responses in a shared cache.
- Prefer responsive, compressed images with explicit dimensions and offscreen lazy loading; use system/self-hosted subset fonts or measure external font cost. Avoid unnecessary animation and large component libraries.
- Keep dependencies minimal and lock them; inspect production dependency count and bundle contribution. Remove unused packages only after checking imports/build/test.

## Original bounded cache sketch

```ts
type Entry<T> = { value: T; expiresAt: number };

export class TtlCache<T> {
  private readonly entries = new Map<string, Entry<T>>();

  constructor(private readonly capacity: number, private readonly ttlMs: number) {}

  get(key: string, now = Date.now()): T | undefined {
    const entry = this.entries.get(key);
    if (!entry || entry.expiresAt <= now) {
      this.entries.delete(key);
      return undefined;
    }
    return entry.value;
  }

  set(key: string, value: T, now = Date.now()): void {
    if (this.entries.size >= this.capacity && !this.entries.has(key)) {
      const oldest = this.entries.keys().next().value;
      if (oldest !== undefined) this.entries.delete(oldest);
    }
    this.entries.set(key, { value, expiresAt: now + this.ttlMs });
  }
}
```

## Evidence boundary

`OBSERVED`: route splitting is present in SmartStadium, Vayu, and Carbon-Twin; data caching/coalescing is described or present in SmartStadium and AirWise (and stale/cache state in Vayu). Exact production bundle and Lighthouse numbers remain `CLAIMED` unless rebuilt/measured. The fixed 3–5k-line hypothesis was not supported by the inventory and is not a rule.