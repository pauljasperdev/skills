# Digest examples

Made-up projects. Each digest answers what was asked, shrinks what wasn't, and lets code and pictures do the explaining.

Shown here as markdown. In T3 every picture and diff below goes in the HTML page instead; [template.html](template.html) renders the mailer question, the migrations decision and a bar chart.

## A research answer with decisions (source 40 lines → digest 10)

Source, summarised: a table of five companies and how they run background jobs, a table of patterns (queues, idempotency keys, retries with backoff, dead-letter queues, cron vs. scheduler), a "what this means for us" table comparing before and after, three decisions each with options and gain/loss, and eight source links.

Digest:

````
**Teams at scale use a queue with retrying workers. We have the queue; retries and a dead-letter queue are missing.**

```
request ──enqueues──► queue ──pulls──► worker ──► done ✓
                        ▲                │ fails
                        └─ retry 1m · 5m · 30m ┘
                                         │ 3rd failure
                                         ▼
                                  + dead-letter queue ──alerts──► Slack

✓ have: queue, worker      + new: retry, dead-letter
```

1. Retries with backoff? ➡️ yes, because a 2-second network blip drops the job today
2. Dead-letter queue with an alert? ➡️ yes, because failed jobs vanish silently today
3. Move cron jobs onto the queue? ➡️ later, because the 4 cron jobs haven't failed this year
````

## Several review questions (each gets its section; expand where he was lost)

His comments on a PR: "why does the API know about the mailer? leak", "what is `sync-check`? no idea what it does", "this is the build?"

Source: a long reply answering all three in prose, plus a long changes table and a review log. A bad digest folds all three into one diagram and drops the code.

Digest:

````
**The leak gets fixed; `sync-check` and `build` are badly named and get renamed.**

### Why does the API know about the mailer?
It shouldn't. The API now only emits an event; the worker owns the mailer.

```
today                                  proposed
api ──calls──► mailer.send()           api ──emits──► OrderPlaced
                                                         │
                                       worker ──subscribes──► mailer.send()
```

```ts
// api/orders.ts
// Now
await mailer.send(confirmation(order))
// After
yield* events.publish(OrderPlaced.make({ orderId: order.id }))
```

### What is `sync-check`?
Skips the slow mobile build when nothing under `apps/mobile/` changed.
- why: a mobile build takes 25 minutes; web-only PRs don't need one
- new name: `mobile-changed`

### Is `build` the build?
No. It's the required check that sums up the mobile jobs, so GitHub gets an answer on every PR.

```
mobile-changed ──yes──► mobile-build ──┐
               └─no────────────────────┴──► mobile-check  (required, passes if skipped or green)
```

1. Rename `build` → `mobile-check`? ➡️ yes, because it never builds anything
````

## A decision (source 25 lines → digest 11)

Source: two options for where database migrations run, each with ✅/❌ adjectives ("clean separation", "race conditions") and arrows without verbs.

Digest:

````
**Run migrations in the deploy pipeline: a failed one stops the deploy instead of taking the app down.**

```
a migration fails halfway:

pipeline   CI ──runs──► DB ✗ ──► deploy stops      old app keeps running   → nothing down
app boot   new app ──runs──► DB ✗ ──► crash-loop   old app already gone    → app down
```

1. Migrations in the pipeline? ➡️ yes, because a broken migration should block a release, not production
   - costs one firewall rule: CI needs network access to the DB
````

## A code change

Source: a paragraph describing a new service's method, its arguments, its errors and its dependencies.

Digest:

````
```ts
interface InvoiceService {
  create(orderId: OrderId, opts?: { pdf?: boolean }):
    Effect<Invoice, OrderNotFound | PdfRenderFailed>
}
// depends on: OrderRepo, PdfRenderer
```
````

## A status report

Source: a paragraph narrating a failed first attempt, the real cause, the fix, a side finding and the PR number.

Digest:

````
**CI deploy fixed** (#212).

```
before  build ──pushes──► :latest ──deploy pulls──► cached :latest   ✗ old code ships
after   build ──pushes──► :<sha>  ──deploy pulls──► :<sha>           ✓
```
````
