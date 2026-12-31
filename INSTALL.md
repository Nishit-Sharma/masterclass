# Install the skill

## Steps for an agent installing this for someone

Do every step yourself; the person you are installing for may not use a terminal. Ask them only if a step needs their password or a choice.

1. Find this host's global skills folder, inside the home folder:
   - Antigravity: `.gemini/config/skills/` (older versions use `.gemini/antigravity/skills/`; use whichever already exists, or create the first)
   - Claude Code: `.claude/skills/`
   - Codex: `.codex/skills/`
   - Any other host: check its docs for where global skills live. Each skill is a folder holding a `SKILL.md`.
2. Put the repository there as a folder named exactly `masterclass`:
   - with git: `git clone https://github.com/Nishit-Sharma/masterclass <skills folder>/masterclass`
   - without git (on a Mac, running `git` can open a developer-tools install prompt): download https://github.com/Nishit-Sharma/masterclass/archive/refs/heads/main.zip, unzip it, and rename the unzipped folder `masterclass-main` to `masterclass`.
3. Check that `<skills folder>/masterclass/SKILL.md` exists. If a `masterclass` folder was already there, back it up before replacing it. This skill used to be called `end-to-end`; if an `end-to-end` folder is there, move it out of the skills folder (to a backup) so the two don't both load.
4. Tell the person to start a new chat (or restart the app) so the skill list reloads, and to check it appears in the host's skills or customizations list. Using it is just asking for things normally; it switches on for any real task.

To update later, pull the repository again, or repeat step 2 into a fresh folder.

## What it needs

Nothing extra. The skill is Markdown and runs with whatever tools the host already has. It installs nothing on its own, and asks before anything that needs a password, an account or money. No private transcripts, bookmark exports, credentials or machine-specific state are needed. Two extras are optional: a saved posts or bookmarks tool, which helps it pick tools you already like, and the GitHub CLI (`gh`), signed in, which lets it look up what the makers of those tools built lately.

## Optional checks for maintainers

These use Python 3's standard library only:

- `python3 scripts/check-workflow-links.py` checks local references, path containment, machine-specific paths and symlinks.
- `python3 scripts/check-workflow-links.py --self-test` exercises its failure cases.
- `python3 tests/readiness_gate.py --self-test` tests the optional evidence ledger.
- `scripts/cloud_mail.sh --self-test` and `scripts/cloud_skills.sh --self-test` test the cloud helper mail and the sending of skills on made-up local repos (need Bash and git).
- `python3 scripts/known_bugs.py --self-test` and `python3 scripts/makers.py --self-test` test the package bug check and the makers finder without going online.
- `python3 scripts/ready_frontier.py --self-test` tests dependency and resource readiness; pass a plan JSON to inspect its frontier without launching work.
- `python3 scripts/reading_log.py --self-test`, `python3 scripts/wait_check.py --self-test`, `python3 scripts/launch_check.py --self-test` and `python3 scripts/sync_check.py --self-test` test the four checks below.
- `node scripts/page_check.mjs --self-test` tests the page check on one good page and broken ones (needs Node and Playwright with a browser).

They check the package, not how well a model follows it. Keep the licence notices in [licenses/](licenses) with the folder.

## Checks agents run while they work

Each prints a one-line result and explains with `--help` what it measures and what it takes on the agent's word. Exit code 0 means go on, 1 means act first, 2 means it was used wrongly. They need Python 3 and use no network.

- `python3 scripts/reading_log.py` opens the sources of a review and records how much of each was shown. A source counts as read only at 100%.
- `python3 scripts/wait_check.py MAP` reads a status map before a lead waits or reports a block. `--template` prints the table it needs.
- `python3 scripts/launch_check.py FILE` finds a missing `worker.md` line, Done, Proof or list of who else is working in a helper's brief.
- `python3 scripts/sync_check.py --against REV --files DIR --reasons FILE` lists each sentence that publishing DIR would lose, and stops until each has a reason. Run it before you publish your own edits to this skill. In a git checkout it leaves out files git ignores; in any other folder every file counts, so take backup copies out first.
- `node scripts/page_check.mjs PAGE --out DIR` opens a page at five widths, saves pictures, and exits 0 when nothing is broken, 1 when something is, 2 when it did not run. It does not judge looks.
- `python3 scripts/find_photos.py "plain noun" --out DIR` downloads free photos (CC0 or public domain) and their sources. It needs the internet and no account.
- `node scripts/treat_photo.mjs IN OUT.png engrave|halftone|dither INK PAPER` turns a photo into two flat colours. It needs ImageMagick.

### Optional: check every helper launch in Claude Code

`launch_check.py --hook` can stop an incomplete launch before it starts. It looks only at sessions that have used masterclass, and lets lookup agents such as Explore and web-fetch through. To turn it on, merge this into the `hooks` part of `.claude/settings.json` in your home folder, with the path of your installed copy:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "^(Agent|Task|mcp__.*__delegate_task)$",
        "hooks": [
          {
            "type": "command",
            "command": "f=\"$HOME/.claude/skills/masterclass/scripts/launch_check.py\"; [ ! -f \"$f\" ] || python3 \"$f\" --hook",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

Keep the `[ ! -f` part: without it, a moved or missing script would stop every launch. Remove the block to turn it off. Other hosts can run `launch_check.py FILE` before a launch instead.
