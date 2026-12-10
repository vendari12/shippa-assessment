# Shipment status

Reduces an unordered, possibly duplicated list of shipment scans to the latest status of each shipment.

The package, its tests, and its uv project are in `shipment/`:

```bash
cd shipment
uv sync
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

The design, the edge cases, and the complexity bound are written up as an mdBook:

```bash
mdbook build    # writes HTML to book/
mdbook serve    # rebuilds and serves with live reload
```

Start at `docs/introduction.md`. The implementation is `shipment/app/status.py`.
