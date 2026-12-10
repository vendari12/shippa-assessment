from datetime import UTC, datetime

import pytest

from app import ScanEvent, latest_status


def at(hour: int, minute: int) -> datetime:
    return datetime(2026, 12, 10, hour, minute)


def test_example():
    events = [
        ScanEvent("e1", "S1", "picked_up", at(9, 0)),
        ScanEvent("e2", "S1", "in_transit", at(11, 0)),
        ScanEvent("e2", "S1", "in_transit", at(11, 0)),
        ScanEvent("e3", "S2", "picked_up", at(10, 0)),
        ScanEvent("e4", "S1", "delivered", at(15, 0)),
    ]

    assert latest_status(events) == {"S1": "delivered", "S2": "picked_up"}


def test_empty_list():
    assert latest_status([]) == {}


def test_single_event():
    events = [ScanEvent("e1", "S1", "picked_up", at(9, 0))]

    assert latest_status(events) == {"S1": "picked_up"}


def test_out_of_order():
    events = [
        ScanEvent("e4", "S1", "delivered", at(15, 0)),
        ScanEvent("e1", "S1", "picked_up", at(9, 0)),
    ]

    assert latest_status(events) == {"S1": "delivered"}


def test_duplicate_event_id_keeps_first_copy():
    events = [
        ScanEvent("e2", "S1", "in_transit", at(11, 0)),
        ScanEvent("e2", "S1", "lost", at(16, 0)),
    ]

    assert latest_status(events) == {"S1": "in_transit"}


def test_equal_timestamp_keeps_first_seen():
    events = [
        ScanEvent("e1", "S1", "picked_up", at(11, 0)),
        ScanEvent("e2", "S1", "in_transit", at(11, 0)),
    ]

    assert latest_status(events) == {"S1": "picked_up"}


def test_shipments_do_not_interfere():
    events = [
        ScanEvent("e1", "S1", "delivered", at(15, 0)),
        ScanEvent("e2", "S2", "picked_up", at(18, 0)),
    ]

    assert latest_status(events) == {"S1": "delivered", "S2": "picked_up"}


def test_mixed_naive_and_aware_times_raise():
    events = [
        ScanEvent("e1", "S1", "picked_up", at(9, 0)),
        ScanEvent(
            "e2",
            "S1",
            "delivered",
            datetime(2026, 12, 10, 15, tzinfo=UTC),
        ),
    ]

    with pytest.raises(TypeError):
        latest_status(events)
