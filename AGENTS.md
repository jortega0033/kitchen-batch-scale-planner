# AGENTS.md

The full repository instructions are in [CLAUDE.md](CLAUDE.md). This file repeats only what an agent needs before it reads that.

## Status

Only the scaffold exists, with no product behaviour. The repository holds the plan (`docs/PROJECT-PLAN.md`), the delivery tooling, the runnable scaffold and the backlog (epic #1). Python is installed on the owner's PC, so every command runs locally and in CI; record both. Chrome checks (KB-06) run on the owner's PC only.

## Commands (the tests, `--help` and `--version` are real (scaffold); `serve` is planned: #2 and #6)

```
python -m unittest discover -s tests
python -m kitchen_batch --help
python -m kitchen_batch serve --port 8771 --data-dir ./data
```

Python standard library only. Do not add a package, a download or a CDN reference. The server binds `127.0.0.1` only.

## Ticket work

To implement a GitHub issue, follow the steps in [.claude/skills/implement-ticket/SKILL.md](.claude/skills/implement-ticket/SKILL.md) and the section "Agent roles" in [CLAUDE.md](CLAUDE.md). The role files in `.claude/agents/` each start with a section "In this repository" that holds the project rules for that role. An agent that cannot delegate to those roles does the before-coding, while-coding and specialist steps itself and says so in the pull request. The review gate and the acceptance gate still apply to every ticket, but the agent that wrote the change cannot pass them: do not push or open the pull request. Stop, report that the gates could not run, and leave the run for the owner. The order is: local evidence, both gates, draft pull request, CI, ready on green CI, then merge or hand over as the merge rule in `CLAUDE.md` says.

## Loop conventions

- The loop runs at L1: report-only, started by hand. It proposes; it does not label, comment, close, edit source, push or merge. Ticket work is not a loop run.
- No scheduler and no loop workflow is installed. Do not add one without the owner's approval.
- See [LOOP.md](LOOP.md) for the manual command and the human gates.
