"""Latest shipment status from an unordered, possibly duplicated scan list.

A scan is a fact: an event id, a shipment id, a status, and the time the
scan happened. The list is not a log. The same event can appear twice, and
a later row can describe an earlier scan. :func:`latest_status` reduces
that list to one status per shipment.
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class ScanEvent:
    """One shipment scan.

    ``event_id`` identifies the scan, not the row. Two rows with the same
    event id are replays of one scan, even when their other fields differ.
    ``time`` is the device time of the scan. It must be comparable with the
    other times in the same call: all naive, or all aware.
    """

    event_id: str
    shipment_id: str
    status: str
    time: datetime


def latest_status(events: list[ScanEvent]) -> dict[str, str]:
    """Return the latest status for each shipment.

    The result maps a shipment id to the status of its newest scan. A scan
    is newer only when its ``time`` is strictly greater, so two scans at the
    same time leave the one seen first in place. A repeated ``event_id`` is
    dropped, whichever copy arrives first.

    An empty list returns an empty dict. Shipments are independent, and the
    input order does not matter.

    Args:
        events: Scan events. May be empty, unordered, and contain duplicate
            event ids.

    Returns:
        The winning status keyed by shipment id.

    Raises:
        TypeError: Two event times cannot be compared, for example one
            naive datetime and one aware datetime.
    """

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
