# Owner decisions

A dated record of the decisions made for this repository, so the rules do not depend on anyone's memory of a conversation. Changing any entry needs the owner. An agent that finds a decision blocking a ticket stops and says so.

The owner made decisions 1 to 10 and 12 for all repositories that get the SDLC kit (on 2026-11-22; 4, 5 and 9 changed on 2026-11-27), and asked on 2026-12-02 to apply the kit here (jortega0033/sdlc-kit v1.4.0). Each row says who decided.

| # | Decision | Source | Date | Implemented in |
|---|---|---|---|---|
| 1 | The instructions, tooling and playbook live on the default branch (`main`). | decided by the owner | 2026-11-22 | `CLAUDE.md`, `.claude/`, `.github/` |
| 2 | Persona agents run automatically during ticket work and carry instructions tailored to this project. | decided by the owner | 2026-11-22 | `.claude/agents/`, `.claude/agency-agents/README.md`, `CLAUDE.md` "Agent roles" |
| 3 | Every open ticket is about app implementation; tooling is installed, not ticketed. | decided by the owner | 2026-11-22 | `.claude/`, `.github/`, `docs/` |
| 4 | Agents take tickets to a pull request and merge the small, low-risk ones themselves; anything critical (business, cost, security, dependencies, CI, agent configuration, hard decisions) waits for the owner's review. Only the owner releases. | decided by the owner | 2026-11-27 | `CLAUDE.md` "Merge rule", `.claude/skills/next-ticket/SKILL.md`, `docs/RELEASING.md` |
| 5 | No scheduler. Ticket work starts only on the owner's go signal (`/next-ticket`), because the repository is used to train AI models. Once started, a run goes on ticket after ticket without stopping. | decided by the owner | 2026-11-27 | `.claude/skills/next-ticket/SKILL.md` |
| 6 | A review gate hook blocks opening, readying or merging a pull request until the gate roles have run after the last code edit. | decided by the owner | 2026-11-22 | `.claude/hooks/role_gate.py`, `.claude/settings.json` |
| 7 | Loop Engineering stays at L1, report-only and unscheduled. | decided by the owner | 2026-11-22 | `LOOP.md`, `loop-constraints.md`, `loop-budget.md` |
| 8 | Continuous integration runs on Linux and Windows; the default branch requires a pull request and green checks. | decided by the owner | 2026-11-22 | `.github/workflows/ci.yml`; branch protection is a repository setting |
| 9 | Permission rules: documented commands and merges are allowed, and nothing asks first, so a started run is not interrupted. Denied: force pushes, pushes to the default branch, merges with `--admin`, `git reset --hard`, `git clean`, deleting the repository, releases and reads of secrets. | decided by the owner | 2026-11-27 | `.claude/settings.json` |
| 10 | Open decisions on tickets are settled with the ticket's stated default; where a ticket states none, the conservative option is taken and flagged in the issue. | decided by the owner | 2026-11-22 | The list below; the issues themselves |
| 11 | Nothing is installed on the owner's PC for this project: Python is already there. No third-party Python package is used, in the application or in tests. | recommended by the orchestrator, following the plan (Python 3 standard-library server, sqlite3, unittest, no external libraries) | 2026-12-02 | `CLAUDE.md` "Commands", `.github/workflows/ci.yml` |
| 12 | The ten UI rules in `docs/ui-quality.md` are binding, and the `ui-ux-pro-max` and `unslop` skills are installed in the repository and used for UI work and for copy. | decided by the owner | 2026-11-22 | `docs/ui-quality.md`, `.claude/skills/` |
| 13 | Visual system: the Pipenzo Flow look tokens. | decided by the owner | 2026-11-23 | `kitchen_batch/static/tokens.css`, `docs/design-tokens.md` |
| 14 | Token rules 14-D1 to 14-D4. | 14-D1 use of yellow decided by the owner; how it is drawn, and 14-D2 to 14-D4, recommended by the orchestrator and adopted under the owner's delegation of 2026-11-23 | 2026-11-23 | `docs/design-tokens.md`; applied in UI tickets |

## Open ticket decisions settled by default (entry 10)

The plan leaves these open. Each is a recommendation by the orchestrator, adopted under entry 10 on 2026-12-02, and holds unless the owner changes it in the issue. None blocks a ticket.

| Issue | Decision | Default |
|---|---|---|
| all | Python versions | 3.12 and 3.13 in CI; the code uses nothing newer than 3.12. The plan says only "Python 3". |
| all | Package name | `kitchen_batch`. The plan names no package. |
| all | Ticket numbers | The plan's KB-01 to KB-06 are GitHub issues #2 to #7; the epic is #1. |
| #2 | Address and data directory | `http://127.0.0.1:8771`, changed with `--port`; `--data-dir` defaults to `./data` (git-ignored). The plan names neither. |
| #2 | Commands of the program | `serve` only, plus `--help` and `--version`. The plan names no other command. |
| #2 | Database file | `planner.sqlite3` in the data directory, created on first start of `serve`. |
| #3 | Error codes | Short snake_case codes, for example `invalid_quantity`, `dimension_mismatch`, `out_of_bounds`; the exact list is written down in #3. |
| #6 | Request size cap | 64 KiB for write routes. The plan asks for a bounded size only. |
| #6 | Algorithm version | Integer string `1`, stored with every revision. |
| #7 | Chrome and Python preflight | Versions are recorded in the QA notes; the plan names no minimum Chrome version. |
| none | Licence | MIT, already in the repository (`LICENSE`). No ticket changes it. |
