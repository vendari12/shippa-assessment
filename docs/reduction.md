# Reducing to a status

The function makes one pass and keeps two structures.

```python
def latest_status(events: list[ScanEvent]) -> dict[str, str]:
    latest: dict[str, ScanEvent] = {}
    seen: set[str] = set()

    for event in events:
        if event.event_id in seen:
            continue
        seen.add(event.event_id)

        current = latest.get(event.shipment_id)
        if current is None or event.time > current.time:
            latest[event.shipment_id] = event

    return {shipment_id: event.status for shipment_id, event in latest.items()}
```

`seen` records event ids that have already been applied. The check comes before the shipment update, so a duplicate never reaches the comparison and cannot replace a newer scan or resurrect an older one.

`latest` holds the winning scan for each shipment, not just the winning status. The status string alone cannot answer "is this newer", so the whole event stays until the pass ends. The comparison is strict. A scan replaces the current winner only when its time is greater, and the first scan for a shipment always wins because there is no current winner.

The return value drops everything except the status. Callers asked for the latest status, and returning the event would couple them to a record they did not ask for.

Nothing is sorted. Sorting the list by time would also produce the right winner, and it would cost more and still need a separate dedupe pass. The map comparison does both jobs while reading each event once.
