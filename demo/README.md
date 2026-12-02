# Demo: routine billing review flow

A small reference demo of the routine billing review flow behind leanx guided worklists: each item is checked on whether it has a code, whether its amount checks out, and whether its information is complete, and each accepted item ends as ready, flagged, or waiting.

## How to run it

From the repository root, or from this folder:

```
python3 demo/routine_demo.py
```

Plain Python, no external packages, no network calls.

## What it does

1. It feeds 8 invented items into a routine review queue.
2. It accepts 6 items and rejects 2 at intake, one as a duplicate item and one for a missing identifier.
3. It checks each accepted item on three facts: whether it has a code, whether its amount checks out, and whether its information is complete.
4. It reports 2 items as ready, 3 as flagged, and 1 as waiting, with the outcome for each item printed by identifier.
5. All of its built in checks pass.

## What it printed when it was tested

Items received 8, items accepted 6, ready 2, flagged 3, and waiting 1. Rejection reasons were duplicate item and missing identifier. B001 and B006 were ready, B002, B003, and B005 were flagged, and B004 was waiting. All checks passed.

## What the sample data is

Every item identifier, code value, amount value, and information value in `routine_demo.py` is invented sample data written only to exercise the flow. Nothing here is a real prescription, a real claim, a real plan, or real product behaviour. A real system would add live claim checks, durable storage, submission itself, and the billing rules of the queue itself. None of that is modeled here, and the demo calls no network.

## Files

1. `routine_demo.py`: the demo. The queue class, the intake rules, the checking rules, the sample items, and the built in assertions.
2. `README.md`: this file.
