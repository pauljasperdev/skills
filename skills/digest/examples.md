# Digest examples

Made-up projects. Each digest is bold headlines, an artifact only where a headline can't stand without it, and the decisions. In T3 the flows and diffs go in the HTML page instead; [template.html](template.html) renders the hotfix steps, the mailer question and the migrations decision.

## A process question

His question: "how do I set the payment keys for a customer's stage? only customer stages, not dev"

Source: the dev process too, a flow of every actor, a table of all five keys with what breaks if each is unset, a "why fill them in first" comparison, a rotation section, a "not there yet" table.

Digest:

````
1. **CI's first deploy creates the five keys empty; later deploys never overwrite them**
2. **A maintainer, signed in to the customer's account, sets each key by hand:**
   ```sh
   aws secretsmanager put-secret-value --profile <customer> \
     --secret-id pay/<stage>/<NAME> --secret-string "$value"
   ```
3. **Functions read the keys when they start; no redeploy**
4. **Set all five before the customer's first login, or functions that start without them stay broken**
````

## Several review questions

His comments on a PR: "why does the API know about the mailer? leak", "what is `sync-check`? no idea what it does", "this is the build?"

Source: a long reply answering all three in prose, a changes table and a review log.

Digest:

````
**The API stops calling the mailer; it emits `OrderPlaced` and the worker sends the mail**

```
today      api ──calls──► mailer.send()
proposed   api ──emits──► OrderPlaced ──wakes──► worker ──calls──► mailer.send()
```

**`sync-check` skips the 25-minute mobile build when nothing under `apps/mobile/` changed**

**`build` builds nothing: it is the required check that passes when the mobile jobs pass or are skipped**

1. Rename `sync-check` → `mobile-changed`, `build` → `mobile-check`? ➡️ yes, because both names say something they don't do
````

## A decision

Source: two options for where database migrations run, each with ✅/❌ adjectives ("clean separation", "race conditions") and arrows without verbs.

Digest:

````
**A failed migration in the pipeline stops the deploy; at app boot it takes the app down**

```
pipeline   CI ──runs──► migration ✗ ──► deploy stops        ✓ old app keeps serving
app boot   new app ──runs──► migration ✗ ──► crash-loop     ✗ old app already gone
```

1. Migrations in the pipeline? ➡️ yes, because a broken migration should block a release, not production
````

## A research answer

Source: a table of five companies and how they run background jobs, a table of patterns, a before/after table, three decisions each with options and gain/loss, eight source links.

Digest:

````
**We have the queue; failed jobs vanish because retries and a dead-letter queue are missing**

1. Retries with backoff? ➡️ yes, because a 2-second network blip drops the job today
2. Dead-letter queue that alerts Slack? ➡️ yes, because failed jobs vanish silently today
3. Move cron jobs onto the queue? ➡️ later, because the 4 cron jobs haven't failed this year
````

## A code change

Source: a paragraph describing a new service's method, its arguments, its errors and its dependencies.

Digest:

````
**`InvoiceService.create` renders the PDF only when asked and fails on a missing order or a failed render**

```ts
interface InvoiceService {
  create(orderId: OrderId, opts?: { pdf?: boolean }):
    Effect<Invoice, OrderNotFound | PdfRenderFailed>
}
```
````

## A status report

Source: a paragraph narrating a failed first attempt, the real cause, the fix, a side finding and the PR number.

Digest:

````
**CI deploy fixed: deploys pull the image by commit, not the cached `:latest`** (#212)
````
