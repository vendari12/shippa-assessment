# Edge cases

## Empty list

Both structures stay empty and the function returns `{}`. No shipment is invented for a list that carried none.

## One scan

The first scan for a shipment has no winner to beat, so it is stored and returned unchanged.

## Duplicate event id

The second row with an event id already in `seen` is skipped. This is deliberate even when the duplicate disagrees:

```text
e2, S1, in_transit, 11:00
e2, S1, lost,       16:00   <- same event id, ignored
```

The result is `in_transit`. Deduping on the whole record instead of the event id would let one scan id carry two statuses, and the later row would silently win. A retried scan should not be able to move a shipment.

## Out of time order

Each scan is compared with the current winner, so a row that arrives first can still lose:

```text
e4, S1, delivered,  15:00
e1, S1, picked_up,  09:00
```

The result is `delivered`. Arrival order is not a proxy for scan time.

## Equal timestamps

The comparison uses `>`, so a tie keeps the scan seen first. The input does not define a tie-break, and the event id is not an ordering. Keeping the first one seen is stable and does not pretend the id has a sequence.

## Several shipments

The map is keyed by shipment id, so a late scan on S2 cannot change S1. Each shipment has its own winner.

## What the function will not repair

**Naive and aware datetimes in one call.** Comparing them raises `TypeError`. Guessing a timezone would pick a status with no basis, so the error propagates. Callers normalize the clock before they call.

**Blank fields.** `ScanEvent` requires all four fields, and the function does not look inside them. An empty `shipment_id` is still a key. Rejecting empty strings belongs at the boundary that builds the event, not in the reduction.

**Status lifecycle.** There is no ranking of statuses. A `delivered` scan at 09:00 loses to a `returned` scan at 10:00, because the later scan is the later fact.

**The same scan delivered identically.** That is the duplicate-id case. It needs no separate rule.
