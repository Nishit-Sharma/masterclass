# Runtime freshness and ownership

Before relying on cached metadata, check when it was collected and what could have changed since. Refresh volatile checks before acting on them.

Before accepting runtime evidence, identify the process and artifact actually under test: PID/port or device instance, repository/build source, launch command, mode, and a unique build marker, served symbol, version, or output that ties it to the intended change. File mtimes or a successful build alone are not that link.

## Establish the chain, not just one link

1. **Source:** resolve the working directory/checkout, revision and relevant dirty/untracked files. A branch name alone does not identify local edits.
2. **Build:** determine whether the command reads source live, builds an artifact, serves a previous output folder, or installs a device bundle. Record relevant mode/configuration without copying secrets. A successful build in another checkout proves the wrong artifact.
3. **Process:** inspect the listener/device session and its executable, command and working directory where supported. Use platform equivalents, such as a listener query followed by a process query; do not assume a port belongs to the task because it is the default port.
4. **Client:** verify the browser URL, proxy/base path, device app and backend mode. Check whether a service worker, cached asset, old tab or another installed app version is supplying the view. For a requested reasoning setting, check that the selected provider or relay exposes it and verify the effective value in the run record. Report it as unverified if absent.
5. **Observed marker:** exercise a harmless existing version/build output or the specific changed behavior and match it to this artifact. Prefer an existing marker; add temporary instrumentation only within scope. A diagnostic marker must reach the tested surface, not merely print in a build log.

For example, a page can load correctly at the expected URL while a background server still serves yesterday's production bundle. The new source and green tests then say nothing about the screenshot. Resolve the serving process, rebuild/restart the owned instance if needed, and observe a marker or changed behavior from the new bundle before taking acceptance captures.

Inspect the project's launch/help output; if behavior differs from the docs, resolve the executable on the launcher's `PATH` and inspect that executable's help. Test/watch/reload behavior can change in CI or production mode. When hot reload is unavailable, explicitly rebuild/restart the owned instance and verify the new artifact before recapturing evidence. For a client and daemon, verify which instances picked up the change independently. When profiling memory, compare usage before, during and after capture to isolate profiler overhead. Use readiness polling with a deadline and a meaningful state, not an arbitrary sleep alone.

A useful readiness probe checks what the next step actually needs: an accepting listener plus a ready route/service, or an installed and responsive device app. “Process exists” is insufficient when startup is still migrating or loading. Poll with a bounded interval, record the last status/error and retain startup logs on timeout. Readiness failure is a setup finding until evidence places it in the product. Once ready, rerun the target behavior; an HTTP 200 health endpoint alone is not that behavior.

Before launching, check whether the desired resource is already in use. Reuse or coordinate with its owner where permitted. Record only the PID/process group, port, temporary paths, and device sessions this task owns. Preserve logs/captures before cleanup; terminate only owned resources. A broad kill by tool name or cleanup of another task's work is not justified.

For conflicting tasks, prefer separate ports, state directories, fixture accounts or workspaces when those are authorized and preserve the intended environment. If one canonical resource is required, give it one owner and serialize writes. Before stopping a long-lived PID, recheck its command/ownership because PIDs can be reused. Do not clear global caches, uninstall another app, sign out a shared session, or kill all instances to manufacture a clean run. Record which owned resources remain for a handoff.

If the target runtime cannot be made fresh or reached, stop that acceptance gate and report the exact mismatch. Continue independent static/fixture work, clearly labeled.

Exit evidence can be compact: `source identity → launch/build mode → process/device → URL/surface → observed marker → readiness/behavior result`, with log/capture pointers and limitations. On a later source/configuration edit, revisit affected links before reusing the old capture.

This procedure does not authorize live-process injection, production restarts, installation, or changes to another task's resources.

## Claude Code auto mode: a rule is ignored or expected work is blocked

Checked against the official [auto mode configuration](https://code.claude.com/docs/en/auto-mode-config) and [permission modes](https://code.claude.com/docs/en/permission-modes) pages on 2026-12-29. Recheck them when behaviour differs. Changing these settings needs the user's yes.

- **Put `autoMode` in the user's own settings** (`.claude/settings.json` in the home folder), managed settings or the `--settings` flag. An `autoMode` block in the project's `.claude/settings.json` or `.claude/settings.local.json` is ignored.
- **Include `"$defaults"` in every `autoMode` list you set** (`environment`, `allow`, `soft_deny`, `hard_deny`). A list without it replaces the built-in entries.
- **Protect project files with `permissions.deny`.** Most file edits in the working directory are approved before the classifier's rules are read, so an `autoMode` rule may never see them. `permissions.deny` applies first and also works from project settings.
- **Turn a lasting limit into a rule.** One stated in chat can be lost when the history is summarised, so use `permissions.ask` or `permissions.deny`. Shell rules match the command as written: `Bash(git push *)` misses `git -C <dir> push`, which needs a PreToolUse hook.
- **Debug from the effective state.** `claude auto-mode config` prints the rules in force and `claude auto-mode defaults` the built-in ones. In the terminal, `/permissions` lists recent blocks. Add a trusted destination to `environment`, and a routine action to `allow`.
