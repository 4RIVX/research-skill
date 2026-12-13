import { describe, expect, it } from "vitest";
import { FixedWindowRateLimiter } from "./rate-limit.js";

describe("FixedWindowRateLimiter", () => {
  it("allows the configured count and reports a retry window", () => {
    let now = 1_000;
    const limiter = new FixedWindowRateLimiter(2, 5_000, 10, () => now);
    expect(limiter.check("client")).toMatchObject({ allowed: true, remaining: 1 });
    expect(limiter.check("client")).toMatchObject({ allowed: true, remaining: 0 });
    expect(limiter.check("client")).toMatchObject({ allowed: false, retryAfterSeconds: 5 });
    now += 5_000;
    expect(limiter.check("client")).toMatchObject({ allowed: true, remaining: 1 });
  });

  it("bounds its bucket map and rejects invalid configuration", () => {
    let now = 0;
    const limiter = new FixedWindowRateLimiter(1, 100, 1, () => now);
    limiter.check("first");
    limiter.check("second");
    expect(limiter.check("second").allowed).toBe(false);
    now = 100;
    expect(limiter.check("third").allowed).toBe(true);
    expect(() => new FixedWindowRateLimiter(0, 100)).toThrow(RangeError);
  });
});