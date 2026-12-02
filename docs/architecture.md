# Implementer map

Status: **only the scaffold exists (empty modules, no product behaviour); the rest is planned.** This page maps the boundaries that [PROJECT-PLAN.md](PROJECT-PLAN.md) requires onto a module layout so that parallel tickets do not collide. It adds no requirement; the plan wins where they differ. The names are the orchestrator's proposal, fixed by the scaffold; a ticket that changes one corrects this page in the same pull request.

## Planned module map

| Boundary | Module | Owns | Parent ticket |
|---|---|---|---|
| Exact quantities | `kitchen_batch/quantities.py` | Quantity parsing, unit normalization, canonical rational strings, limits, field errors | #3 |
| Catalog and plan validation | `kitchen_batch/catalog.py` | Ingredient and recipe records, references, dimension lock, plan input validation, limits | #2, #3 |
| Batch allocation | `kitchen_batch/batches.py` | Capped batches per recipe, per-batch quantities, batch limit | #4 |
| Stock reconciliation | `kitchen_batch/stock.py` | Need, shortage, packs, receipt, covered, leftover, uncovered, plan status | #5 |
| Revisions | `kitchen_batch/revisions.py` | SQLite schema, save transaction, save IDs, snapshots, load, diagnostics | #2 (first save), #6 |
| HTTP | `kitchen_batch/server.py` | Loopback bind, request guards, routes, preview, save, load, static assets | #2, #6 |
| Browser assets | `kitchen_batch/static/` | Catalog editor, plan form, batch and shopping tables, print view | #2, #6 |
| Command line | `kitchen_batch/cli.py`, `kitchen_batch/__main__.py` | Argument parsing, `--help`, `--version`, `serve` (a stub in the scaffold) | scaffold; `serve` in #2 |
| Test oracle | `tests/expected.py` | Fixture A and B tables of the plan as independent values | #3 to #7 |

Dependency direction: `server` depends on `revisions`, `stock`, `batches` and `catalog`; `stock` and `batches` on `quantities`; `cli` on `server`; `revisions` on `catalog`, `batches` and `stock` (the save transaction computes the report); `catalog` on `quantities`. `quantities` imports nothing from the package and nothing from HTTP or storage. `tests/expected.py` imports nothing from the package.

## Freeze points

Parallel tickets rely on these shapes. A ticket that changes a frozen shape updates this page and every dependent ticket in the same pull request.

- **Quantity contract** (canonical reduced-fraction strings, unit normalization, field error shape with path, code and message): ticket #3 writes it down here before #4 and #5 start in parallel.
- **Plan input and report JSON, revision record and SQLite schema version 1**: ticket #2 writes the first version down, #6 completes it.
- **Algorithm version**: set in #6 and stored with every revision.

## What is verified where

Python tests run locally and in CI on Linux and Windows against a separate temporary data directory per suite. CI runs only the standard-library tests; the scaffold adds no browser step. Chrome checks, including print and the offline run of #7, are manual on the owner's PC unless a ticket states a headless run.
