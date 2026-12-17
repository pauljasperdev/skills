# Digest examples

Made-up projects, real failure patterns.

## Bold is not a digest

He asked: "do we need a second login for admin? it feels too complex"

❌ Every fact survived and got bold. He reads the same wall:

````
**There are no separate admin users; "admin" is a role that the same sign-in can pick, and it lasts one hour while the developer role lasts twelve**

**The switch keeps the same portal and only changes where the users come from, so nobody needs a new password for the portal itself**

**A policy can't enforce the second factor, because the role doesn't reliably report it, so the portal setting is the real lock**

**Root logins are covered: member accounts have no root credentials**

1. Should we enforce the second factor in the portal rather than by policy? ➡️ yes, because a policy would lock out CI
````

❌ Cut to a stub. He has to scroll up to decode it:

````
1. One sign-in, two roles? ➡️ Yes
2. Portal setting, not policy? ➡️ Yes
````

✅ Chosen: he wants to know how many logins he has.

````
**One login. You pick the role after it.**

```
you ──sign in──► portal ──pick──► developer   every day, dev account only
                        └─pick──► admin       rarely, every account, 1 hour
```
````

Everything else (portal switch, second factor, root) fails the test: he'd decide nothing differently.

## Why is this blocked?

He asked: "the PR says needs human. what is wrong?"

❌ Four facts about threads, checks, timestamps and labels, then "I merge dev into the PR? ➡️ yes".

✅

````
**The preview deploy failed, not your code**

```
preview deploy ──needs──► permission to attach roles   ✗ missing on this branch
                                                        ✓ already on dev
```

Next: merge `dev` into the PR. That reruns the deploy and clears the label. Go?
````

The merge is no decision with options and reasons: one line, and he says go.

## How do I do it?

He asked: "how do I set the payment keys for a customer?"

✅

````
**You set them by hand, after the first deploy**

1. CI deploys the customer's stage. It creates five empty keys.
2. You sign in to the customer's account and fill each one:
   ```sh
   aws secretsmanager put-secret-value --profile <customer> \
     --secret-id pay/<customer>/STRIPE_SECRET_KEY --secret-string "$value"
   ```
3. The app reads them on its next start. No redeploy.

Fill all five before the customer logs in. A job that starts without its key stays broken.
````

## Is this code right?

He asked: "why does the API know about the mailer?"

✅

````
**It shouldn't. The worker sends the mail now.**

```diff
  // api/orders.ts
- await mailer.send(confirmation(order))
+ yield* events.publish(OrderPlaced.make({ orderId: order.id }))
```
````

## A real decision

He asked: "where should migrations run?"

✅ One failure, played through both choices:

````
**Run migrations before the deploy**

```
a migration fails
  before the deploy   deploy stops     ✓ old app keeps running
  when the app boots  app crash-loops  ✗ old app is already gone
```

1. Before the deploy? ➡️ yes, because a broken migration then never reaches customers. It costs CI access to the database.
````

## I don't understand this

He asked: "what is an event log? I have to explain it to the CEO"

❌ One dense page with every concept, its academic name and its sources.

✅ A walkthrough ([walk.html](walk.html)), one order followed from start to end, one new idea per step:

1. Anna orders a lamp. Today we store: `status = paid`.
2. She says she never paid. `status` can't tell us what happened.
3. So we store every step instead of the last state.
4. Now we can replay it and see the payment at 14:02.
5. That list is the event log.

The name comes last, after he has seen the thing.
