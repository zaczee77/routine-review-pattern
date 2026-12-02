# Routine billing review pattern

## The idea in one paragraph

Routine billing review is a checking job. Each item arrives with three facts: whether it has a code, whether its amount checks out, and whether its information is complete. The checking gives each item exactly one named outcome. Ready means every check passed and the information is complete. Flagged means the information is complete but a check did not pass, so a person should look. Waiting means the information is still incomplete. The pattern is drawn from leanx, where routine billing review runs as one of the guided worklists for pharmacy billing, while the underlying records stay in the pharmacy approved system.

## Why the same checks matter

A routine queue only works when routine means the same thing for every item. When each reviewer invents a personal order, some checks get skipped and the outcomes stop meaning the same thing from one item to the next. A short fixed check list makes the outcome trustworthy: ready always means the same three facts held, and flagged always means a named check failed.

## Why incomplete information goes to waiting first

An item cannot be judged ready or flagged with confidence when part of its information is missing. A missing fact could change either check once it arrives. Waiting is the honest outcome in that case. Waiting is not a failure state. It is the state that says the item is real, it is in the queue, and it will be checked when its information is complete.

## Why a failed check goes to a person

A failed code check or a failed amount check is not a reason to guess a fix inside a routine flow. It is a reason to flag the item for a person who can see the full record in the approved system. The routine flow stays fast for the items that pass cleanly, and the items that need judgment get judgment instead of a shortcut.

## Rules the demo enforces

1. Intake accepts each item identifier once. A repeated identifier is rejected as a duplicate item, and a blank identifier is rejected as a missing identifier.
2. Checking reads three facts per item: whether it has a code, whether its amount checks out, and whether its information is complete.
3. Incomplete information gives the outcome waiting, whatever the other facts say.
4. Complete information with both checks passing gives the outcome ready.
5. Complete information with any check failing gives the outcome flagged.
6. Every accepted item receives exactly one outcome, and the queue counts each outcome.

## What the demo shows, and what it does not show

The demo shows the checking at miniature scale: 8 items received, 6 accepted, 2 rejected at intake, 2 ready, 3 flagged, and 1 waiting, with all checks passing. It does not show the leanx product, live claim checks, durable storage, submission, or any real billing work, and it claims no usage or quality result. It is a reference implementation of the checking flow, written in plain Python with no external packages.

## Where the pattern fits

The pattern fits any routine review queue where the same small set of facts decides whether work can move forward. Pharmacy billing routine review is the example on his record, through leanx. The same shape would fit other guided queues where each item needs a fixed check list, a clear pass state, and a clear route to a person when a check fails.

## Links

1. leanx: https://leanx-nirmeetrao77.replit.app
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
