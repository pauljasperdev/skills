# Digest examples

Made-up projects. Each pair shows one source and its digest. Match the tracing, the selection and the showing; your forms come from your content.

## A decision: where database migrations run

Source:

> **Q2 · Migrations: pipeline or boot?**
> ```
> A  CI ──► DB             B  app ──► DB
> ```
> - **A, in the pipeline**
>   - ✅ clean separation
>   - ❌ needs network access
> - **B, on app boot**
>   - ✅ simpler, no infra change
>   - ❌ possible race conditions
>
> ➡️ **A**

What's wrong: the arrows say nothing, "clean separation" and "race conditions" are adjectives, and nothing shows what happens when a migration fails, which is what decides it.

Digest:

````
### 2. Where should database migrations run?

Scenario: a migration fails halfway through a deploy.

```
A  in the deploy pipeline
   CI ──runs migration──► DB   ✗ fails
   CI ──stops──► deploy never starts
   app: old version keeps running on the old schema        → nothing down

B  when the app boots
   new instance ──runs migration──► DB   ✗ fails
   new instance crashes, restarts, crashes …
   old instances were already replaced                     → app down
```

- **A**
  - gain: a failed migration stops the deploy; users see nothing
  - loss: CI needs network access to the DB, one firewall rule
- **B**
  - gain: no infra change
  - loss: a failed migration takes the app down. Two instances booting at once both run it, so it needs a lock

➡️ **A**. A broken migration should block a release, not take production down.
````

## A code change

Source:

> The new `InvoiceService` exposes a method that takes the order's ID and an optional flag for whether a PDF should be rendered. It returns an effect that either succeeds with the invoice record, or fails with a not-found error when the order doesn't exist, or a render error when the PDF step fails. The service depends on the order repository and the PDF renderer, which are provided through layers.

Digest:

````
### `InvoiceService` (new)

```ts
interface InvoiceService {
  create(orderId: OrderId, opts?: { pdf?: boolean }):
    Effect<Invoice, OrderNotFound | PdfRenderFailed>
}
// depends on: OrderRepo, PdfRenderer
```
````

## A status report

Source:

> I looked into the failing deploy. At first I thought the role was missing a permission, so I added `ecr:GetAuthorizationToken`, but that didn't change anything. Then I noticed the workflow uses the cached image tag from the previous run. After switching the tag to the commit SHA the deploy went through on the second attempt. I also noticed that the staging job doesn't run tests, which might be worth looking at later. The PR is #212.

Digest:

````
**CI deploy fixed**, merged in #212.

```
before  build ──pushes──► :latest ──deploy pulls──► cached :latest   ✗ old code ships
after   build ──pushes──► :<sha>  ──deploy pulls──► :<sha>           ✓ this commit ships
```

- Needs you: nothing.
````

What changed: the verdict up front, the cause as a before/after picture with labelled arrows. The dead end and the side finding are left out; he asks if he wants them.
