# Running the code

The package lives in `shipment/`. Its dependencies are declared in `shipment/pyproject.toml` and locked by uv. The runtime package has none. pytest and Ruff are in the `dev` group.

From `shipment/`:

```bash
uv sync
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

`uv sync` creates `shipment/.venv` and installs the package editable from `shipment/app/` plus the dev group. `uv run` uses that environment, so neither tool needs to be installed globally.

Eight tests cover the example, an empty list, a single scan, out-of-order input, a conflicting duplicate, an equal-timestamp tie, two shipments, and mixed naive and aware datetimes.

To call it:

```python
from datetime import datetime

from app import ScanEvent, latest_status

events = [
    ScanEvent("e1", "S1", "picked_up", datetime(2026, 12, 10, 9, 0)),
    ScanEvent("e4", "S1", "delivered", datetime(2026, 12, 10, 15, 0)),
]

assert latest_status(events) == {"S1": "delivered"}
```

Build this book from the repository root:

```bash
mdbook build
```

The HTML is written to `book/`. `mdbook serve` builds it and reloads on change. The book source is `docs/`, separate from the Python package in `shipment/`.
