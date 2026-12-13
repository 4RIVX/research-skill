export type RateLimitDecision = {
  allowed: boolean;
  remaining: number;
  retryAfterSeconds: number;
};

type WindowEntry = { count: number; resetAt: number };

export class FixedWindowRateLimiter {
  private readonly windows = new Map<string, WindowEntry>();

  constructor(
    public readonly limit: number,
    private readonly windowMs: number,
    private readonly maxEntries = 2_000,
    private readonly now: () => number = Date.now,
  ) {
    if (!Number.isInteger(limit) || limit < 1 || windowMs < 1 || maxEntries < 1) {
      throw new RangeError("Rate-limit values must be positive.");
    }
  }

  check(key: string): RateLimitDecision {
    const currentTime = this.now();
    const existing = this.windows.get(key);
    if (existing && existing.resetAt > currentTime) {
      if (existing.count >= this.limit) {
        return {
          allowed: false,
          remaining: 0,
          retryAfterSeconds: Math.max(1, Math.ceil((existing.resetAt - currentTime) / 1_000)),
        };
      }
      existing.count += 1;
      return { allowed: true, remaining: this.limit - existing.count, retryAfterSeconds: 0 };
    }

    this.makeRoom(currentTime, key);
    this.windows.set(key, { count: 1, resetAt: currentTime + this.windowMs });
    return { allowed: true, remaining: this.limit - 1, retryAfterSeconds: 0 };
  }

  private makeRoom(now: number, key: string): void {
    if (this.windows.size < this.maxEntries || this.windows.has(key)) return;
    for (const [entryKey, entry] of this.windows) {
      if (entry.resetAt <= now) this.windows.delete(entryKey);
    }
    if (this.windows.size >= this.maxEntries) {
      const oldest = this.windows.keys().next().value;
      if (oldest !== undefined) this.windows.delete(oldest);
    }
  }
}