# The scan event

```python
@dataclass(frozen=True)
class ScanEvent:
    event_id: str
    shipment_id: str
    status: str
    time: datetime
```

The class is frozen. A scan is a record of something that already happened, and nothing in the reduction should be able to rewrite one.

The four fields are not interchangeable, and two of them are easy to misuse.

`event_id` identifies the scan, not the row in the list. Two rows that share an event id are two deliveries of one scan. They are not two scans that happened to look alike. This holds even when the copies disagree about the status or the time: a replay that contradicts the first copy is still a replay, and the first copy stands.

`time` is the time the scan happened on the device, not the time the row was received. That is the only clock the comparison uses. It has one requirement: every time in a single call must be comparable. Python cannot order a naive datetime against an aware one, and the function does not try to.

`shipment_id` is the key the result is grouped by. `status` is an opaque string. The function does not know that `delivered` is further along than `picked_up`, because a later scan can legitimately be `failed` or `returned`. Latest means latest in time.
