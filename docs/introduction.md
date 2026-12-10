# Introduction

A driver's phone reports a shipment scan as four values: an event id, a shipment id, a status, and the time of the scan. The list that arrives for processing has two properties that a naive "last row wins" read gets wrong.

- The same event can appear more than once. A phone retries when it loses the response.
- The list is not sorted by time. A scan can arrive after a scan that happened later.

`latest_status` takes that list and returns one status per shipment: the status on the scan with the greatest time. This book describes the function, the cases it handles, what it refuses to guess at, and how to run it.

The implementation is `shipment/app/status.py`. The tests are `shipment/tests/test_status.py`.
