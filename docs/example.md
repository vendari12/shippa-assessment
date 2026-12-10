# Worked example

Take the list from the problem statement. It is written here in the order it arrives.

| Event | Shipment | Status | Time |
| --- | --- | --- | --- |
| e1 | S1 | picked_up | 09:00 |
| e2 | S1 | in_transit | 11:00 |
| e2 | S1 | in_transit | 11:00 |
| e3 | S2 | picked_up | 10:00 |
| e4 | S1 | delivered | 15:00 |

Walk the pass.

1. `e1` is new. S1 has no winner, so S1 becomes `picked_up` at 09:00.
2. `e2` is new. 11:00 is later than 09:00, so S1 becomes `in_transit`.
3. `e2` is already in `seen`. The row is skipped, even though it would not have changed the result.
4. `e3` is new. S2 has no winner, so S2 becomes `picked_up` at 10:00. S1 is untouched.
5. `e4` is new. 15:00 is later than 11:00, so S1 becomes `delivered`.

The returned map is:

```text
S1 -> delivered
S2 -> picked_up
```

S2 never had a second scan, so its only scan stands. S1 had three distinct scans and one replay, and the replay did not participate in the comparison.
