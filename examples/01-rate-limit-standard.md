# Add rate limiting to the login route

**Kind: illustrative.** Written by hand to show the loop. Not model output. The repository and file names are made up.

**Prompt:** "Add rate limiting to the login route."

```
Mode: Standard

Orient
  Opened src/routes/auth.ts (login handler, POST /login), src/middleware/index.ts,
  and package.json. Found src/middleware/limiter.ts, an existing express-rate-limit
  instance used only by /signup. Tests live in test/auth.test.ts.
  Goal: limit repeated failed or rapid login attempts. Check: a test that the
  6th request in a minute gets 429.

First impulse
  Write a new in-memory middleware with a Map of IP -> count.

Diverge
  H1  New in-memory limiter for /login.
      Evidence: none. Fails on more than one server process: counts are per process.
  H2  Reuse the limiter in src/middleware/limiter.ts with a stricter config.
      Evidence: it is already wired for /signup and backed by the Redis store
      configured in src/config.ts. Fails if its key function is not per-account.

Critique
  H1 duplicates code that already exists and breaks behind two instances.
  H2: limiter.ts keys on req.ip only. Login abuse targets one account from many
  IPs, so an IP-only key is weak. That is a real gap, not a reason to drop H2.

Choose
  H2, with a second key on the submitted email. (Likely) I did not check how
  the proxy sets req.ip. If it is the proxy address, every user shares one bucket.
  What would change my mind: req.ip being the proxy address.

Verify
  Read app.ts: `app.set("trust proxy", 1)` is present, so req.ip is the client IP.
  Added the limiter to the route, wrote the 6th-request test, ran
  `npm test -- auth`: 14 passed.

Mode: Standard
First impulse: new in-memory middleware keyed by IP
Choice: reuse the existing limiter, keyed by IP and email (Likely)
Delta: changed from first impulse because a Redis-backed limiter already exists and in-memory counts break with two instances
Verified: npm test -- auth, 14 passed; not verified: behaviour behind the real load balancer
```
