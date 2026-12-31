# masterclass

A portable agent skill that turns a rough request into a clear brief, picks a playbook that fits, and carries the work through to a checked finish: an answer, a draft, a design, research, a review, or a working change. It was called `end-to-end` before; replace an old `end-to-end` folder with this one.

## What it does

- **Writes the brief for you.** Say it roughly. It works out the goal, what done looks like and how to prove it, and asks only what it cannot find out itself.
- **Picks strong tools, new ones included.** It starts from tools you saved, then looks at what their makers built lately and at recent GitHub projects. A tool being new is not a reason to skip it, and an older one stays ready as the fallback.
- **Runs a team.** One agent can lead helpers that build, test, research and review, on your computer or in the cloud.
- **Shows proof.** It uses the result the way you would before saying it works, says what it did not check, and has a second agent look over bigger visible changes.
- **Asks less.** It acts on what can be undone and tells you, and asks about names, looks, money, personal facts and anything public. Merging and deploying follow the answer you give once per project.
- **Shows you three ideas first.** For a new page or app screen it paints three different first screens that suit the subject, and builds the one you pick.
- **Remembers.** It keeps notes as it goes, so long work survives a restart.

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
- **stack it**, the main agent (Bonkar, "Bonk" for short) works with helper agents
- **split it**, Bonkar sends separate leads, each with its own helpers, to areas such as design, research and building

With stack and split, helpers can run in the cloud on your existing plan, so heavy builds and tests don't slow your computer. It offers a one-time setup, copies code only to a private repo in your own account, asks first about a client's or employer's code, and keeps passwords, keys and real customers' records out. Cloud helpers have been tested with Claude Code only.

At any time you can say **wait**, **reset**, **slow**, **try it** (small fast changes, no long checks), **ship it** (full checks once, then finish), **all but live** (do everything and stop before it goes live), **just get it done** or **green light**. Say **max it out** (or "as good as it can be") to push one result as far as it can go, measuring each change and keeping only the ones that beat the last. To make the best finished result the default on every task, say so in the first-run questions.

You don't need to remember prompts. A rough complaint such as "CI is slow", "this project is a mess", "find bugs in this", "nobody finds my site" or "is this contract ok to sign?" starts the matching procedure.

## What's inside

- [`SKILL.md`](SKILL.md) is the entry point and router.
- [`playbooks/`](playbooks) holds the procedures each route loads (frontend, delegation, best possible, verification, PR readiness, research, writing and more).
- [`playbooks/roles/`](playbooks/roles) holds cards for helper agents. Every helper reads `worker.md`, then one role card (implementer, reviewer, verifier, researcher, board-builder, ethan, site-lead), so briefs stay short and the rules survive the main agent's context resets.
- [`scripts/`](scripts) and [`tests/`](tests) hold the link checker, a page check that opens a page at five widths and fails on breakage, the scripts that carry mail and skills to cloud helpers, a dependency-frontier helper, a check of installed npm packages against a public bug index, a finder for recent projects by the makers behind what you saved, four checks for a lead (what was really read, whether it is safe to wait, whether a helper's brief is complete, and what a sync would lose), the readiness-gate self-test and behavioural test scenarios (no results are published yet).

## Check the package

```sh
python3 scripts/check-workflow-links.py
```

Licence notices are in [licenses/](licenses).
