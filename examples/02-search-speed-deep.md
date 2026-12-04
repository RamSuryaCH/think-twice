# Make search faster

**Kind: illustrative.** Written by hand to show the loop. Not model output. The numbers are invented for the example.

**Prompt:** "Make search faster."

```
Mode: Deep  (ambiguous intent, and the generic answer is "add caching")

Orient
  Read the search handler and the last week of request logs in the repo's
  fixtures: p50 120 ms, p95 2.4 s, with the slow tail on queries with 3+ filters.
  The request does not say what "faster" means.

First impulse
  Add a cache in front of the query.

Diverge
  H1  Latency of the slow tail: the 3+ filter queries scan the table.
      Evidence: EXPLAIN on a slow query shows a sequential scan on items.
      Falsified if an index does not change the plan.
  H2  Throughput: the endpoint is fine per request but the pool saturates at peak.
      Evidence: none yet. Needs pool metrics.
  H3  Perceived speed: the UI waits for the full result set.
      Evidence: the client code awaits all pages before rendering.

Critique
  A cache helps repeated queries. The slow ones are long-tail filter combinations,
  so hit rate would be low. H2 has no evidence. H1 and H3 both have evidence and
  need different work, so this is a product decision.

Choose
  Needs one decision from the user: tail latency (H1), perceived speed (H3), or both.
  My pick if forced: H1 first, because it is measurable and small. (Likely)

Verify
  Ran EXPLAIN on the slowest query: sequential scan confirmed. Did not test the
  index yet because it changes the schema and the user has not chosen.

Mode: Deep
First impulse: add a cache in front of the query
Choice: ask which of tail latency or perceived speed matters; recommend an index for the tail (Likely)
Delta: changed from first impulse because the slow queries are rarely repeated, so a cache would not help them
Verified: EXPLAIN shows a sequential scan; not verified: that an index fixes the p95
```
