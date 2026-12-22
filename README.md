# masterclass

A portable agent skill that turns a rough request into a clear brief, picks a playbook that fits, and carries the work through to a checked finish: an answer, a draft, a design, research, a review, or a working change. It was called `end-to-end` before; replace an old `end-to-end` folder with this one.

## Install

The easiest way is to tell your coding agent "Install the masterclass skill from https://github.com/Nishit-Sharma/masterclass". The steps it follows are in [INSTALL.md](INSTALL.md).

To do it by hand, put this folder, named `masterclass`, inside your assistant's global skills folder, then start a new chat:

| Assistant | Global skills folder (inside your home folder) |
|---|---|
| Antigravity | `.gemini/config/skills/` (older versions use `.gemini/antigravity/skills/`) |
| Claude Code | `.claude/skills/` |
| Codex | `.codex/skills/` |

## Using it

Ask for things normally. On first use it asks a few short questions, including how many agents should work for you:

- **solo**, one agent does everything
- **stack it**, the main agent (the IGL) works with helper agents
- **split it**, the IGL sends separate leads, each with its own helpers, to areas such as design, research and building

At any time you can say **wait**, **reset**, **slow**, **just get it done** or **green light**. Say **max it out** (or "as good as it can be") to push one result as far as it can go, measuring each change and keeping only the ones that beat the last. To make the best finished result the default on every task, say so in the first-run questions.

## What's inside

- [`SKILL.md`](SKILL.md) is the entry point and router.
- [`playbooks/`](playbooks) holds the procedures each route loads (frontend, delegation, best possible, verification, PR readiness, research, writing and more).
- [`playbooks/roles/`](playbooks/roles) holds cards for helper agents. Every helper reads `worker.md`, then one role card (implementer, reviewer, verifier, researcher, board-builder, front-desk, site-lead), so briefs stay short and the rules survive the main agent's context resets.
- [`scripts/`](scripts) and [`tests/`](tests) hold the link checker, a dependency-frontier helper, the readiness-gate self-test and behavioural test scenarios.

## Check the package

```sh
python3 scripts/check-workflow-links.py
```

Licence notices are in [licenses/](licenses).
