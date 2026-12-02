# Routine billing review pattern

A pattern note and a small runnable reference demo for running routine billing review as a guided worklist where every item ends in a clear state. The pattern is drawn from leanx, an automated agent for pharmacy billing built by Nirmeet Rao and live at leanx-nirmeetrao77.replit.app. In leanx, guided worklists cover routine billing review, rejection follow up, and eligibility review, while prescription and claim records stay in the pharmacy approved system. He builds AI native products across healthcare, payments, and enterprise SaaS.

## The problem

Routine review fails when every item is looked at in a different way. One reviewer checks the code and forgets the amount. Another checks the amount and forgets whether the information is complete. Items that are ready move slowly, items that need attention look finished, and items that are waiting get treated as if they were done.

The fix is to check every item on the same three facts and to give it exactly one outcome. Ready means the code is present, the amount checks out, and the information is complete. Flagged means the information is complete but a check did not pass, so a person needs to look. Waiting means the information is not complete yet. Nothing is left in an unnamed middle state.

## What the pattern requires

1. One queue holds the items to review, and intake rejects a duplicate item and an item with no identifier.
2. Each accepted item is checked on three facts only: whether it has a code, whether its amount checks out, and whether its information is complete.
3. An item with incomplete information goes to waiting, whatever the other checks say.
4. An item with complete information is ready only when both the code check and the amount check pass.
5. An item with complete information and any failed check is flagged for a person.
6. The queue reports counts for each outcome, so a reviewer can see at a glance how much work is ready, how much is flagged, and how much is waiting.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 8 invented items into a routine review queue. Six items are accepted, and two are rejected, one as a duplicate item and one for a missing identifier. Of the six accepted items, 2 end as ready, 3 end as flagged, and 1 ends as waiting. All of its built in checks pass.

The docs folder holds the pattern note: why the same checks matter, why incomplete information goes to waiting first, why a failed check goes to a person, and what the demo does and does not model.

## What this is not

This demo is not the leanx product and it is not a billing system. It tracks invented item identifiers in memory only, and it holds no prescription records, no claim records, and no patient information. No metrics, users, or outcomes are claimed for leanx here, and all sample items are labelled invented. A real system would add the steps this demo does not model, such as live claim checks, durable storage, submission itself, and the billing rules of the queue itself. None of those are modeled here.

## Links

1. leanx: https://leanx-nirmeetrao77.replit.app
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
