#!/usr/bin/env bash
# Send the skills a cloud helper needs, over a branch of the shared private repo.
# A cloud helper starts without the skills installed on the lead's computer.
#
#   cloud_skills.sh REPO BATCH FOLDER...   copy each skill folder (one that holds SKILL.md) to the branch
#        skills/BATCH and print the lines for the helper's brief. Run it again to add or replace skills.
#   cloud_skills.sh --self-test
#
# REPO is a clone of the shared repo. Links are followed. Left out: .git, node_modules, caches and .env files.
# Nothing is sent when a file looks like it holds a key or password (exit 9). Exit 8 means the push was refused.
set -euo pipefail
usage(){ sed -n '2,11p' "$0" | sed 's/^# \{0,1\}//'; exit 64; }

self_test(){
  local d me out rc; me="$(cd "$(dirname "$0")" && pwd)/$(basename "$0")"; d=$(mktemp -d); trap "rm -rf '$d'" EXIT
  export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.invalid
  ok(){ echo "ok   $1"; }; bad(){ echo "FAIL $1: $2"; exit 1; }
  git init -q --bare "$d/hub.git"; git init -q "$d/seed"; git -C "$d/seed" commit -q --allow-empty -m seed; git -C "$d/seed" push -q "$d/hub.git" HEAD:refs/heads/main
  git clone -q -b main "$d/hub.git" "$d/lead"; git clone -q -b main "$d/hub.git" "$d/helper"
  mkdir -p "$d/s/one/refs" "$d/s/one/node_modules/x" "$d/s/skill" "$d/real" "$d/s/leaky" "$d/s/none"
  printf -- '---\nname: one\n---\nfirst\n' >"$d/s/one/SKILL.md"; echo deep >"$d/s/one/refs/a.md"; echo junk >"$d/s/one/node_modules/x/i.js"; echo 'A=1' >"$d/s/one/.env"
  printf '#!/bin/sh\necho ran\n' >"$d/s/one/run.sh"; chmod +x "$d/s/one/run.sh"
  printf -- '---\nname: "two"\n---\nsecond\n' >"$d/real/SKILL.md"; rmdir "$d/s/skill"; ln -s "$d/real" "$d/s/skill"
  printf -- '---\nname: leaky\n---\n' >"$d/s/leaky/SKILL.md"; printf 'token = "%s%s"\n' ghp_ abcdefghijklmnopqrstuvwxyz0123456789 >"$d/s/leaky/note.md"
  out=$("$me" "$d/lead" t "$d/s/one" "$d/s/skill/"); case $out in *"/tmp/skills/one/SKILL.md"*"/tmp/skills/two/SKILL.md"*) ok "prints what the helper should read, by each skill's own name";; *) bad print "$out";; esac
  get(){ rm -rf "$d/got"; mkdir "$d/got"; git -C "$d/helper" fetch -q origin skills/t; git -C "$d/helper" archive FETCH_HEAD | tar -x -C "$d/got"; }
  get; [ "$(cat "$d/got/one/refs/a.md")$(tail -1 "$d/got/two/SKILL.md")$("$d/got/one/run.sh")" = deepsecondran ] && ok "arrives whole, through links, scripts still runnable" || bad whole "$(find "$d/got")"
  [ ! -e "$d/got/one/node_modules" ] && [ ! -e "$d/got/one/.env" ] && ok "leaves out packages and .env files" || bad junk "$(find "$d/got")"
  rm "$d/s/one/refs/a.md"; echo new >"$d/s/one/refs/b.md"; "$me" "$d/lead" t "$d/s/one" >/dev/null; get
  [ ! -e "$d/got/one/refs/a.md" ] && [ -e "$d/got/one/refs/b.md" ] && [ -e "$d/got/two/SKILL.md" ] && ok "a second run replaces that skill and keeps the others" || bad again "$(find "$d/got")"
  rc=0; out=$("$me" "$d/lead" u "$d/s/one" "$d/s/leaky" 2>&1) || rc=$?; case "$rc $out" in 9*leaky/note.md*) ok "a key stops the whole send and names the file";; *) bad leak "$rc $out";; esac
  case $out in *abcdefghij*) bad echo "printed the key";; esac; git ls-remote --exit-code "$d/hub.git" refs/heads/skills/u >/dev/null 2>&1 && bad sent "leaky batch reached the repo" || ok "nothing was sent, and the key was not printed"
  rc=0; "$me" "$d/lead" t "$d/s/none" >/dev/null 2>&1 || rc=$?; [ $rc = 64 ] && ok "a folder without SKILL.md is refused" || bad none "$rc"
  [ -z "$(git -C "$d/lead" status --porcelain)" ] && [ "$(git -C "$d/lead" branch --show-current)" = main ] && ok "working tree untouched" || bad tree dirty
  echo "self-test passed"; }

[ "${1:-}" = --self-test ] && { self_test; exit 0; }
[ $# -ge 3 ] || usage
repo=$(cd "$1" && git rev-parse --absolute-git-dir) batch=$2; shift 2
case $batch in *[!A-Za-z0-9._-]*) usage;; esac
export GIT_TERMINAL_PROMPT=0
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT; mkdir "$tmp/tree"; names=()
for dir in "$@"; do
  [ -f "$dir/SKILL.md" ] || { echo "NOT A SKILL FOLDER (no SKILL.md): $dir" >&2; exit 64; }
  name=$(sed -n 's/^name:[[:space:]]*//p' "$dir/SKILL.md" | head -1 | tr -d "\"'\r" | sed 's/[[:space:]]*$//')
  case $name in ''|.*|*[!A-Za-z0-9._-]*) name=$(basename "$(cd "$dir" && pwd)");; esac
  mkdir -p "$tmp/tree/$name"
  (cd "$dir" && tar -chf - --exclude .git --exclude node_modules --exclude __pycache__ --exclude .venv --exclude .DS_Store --exclude '.env' --exclude '.env.*' .) | tar -xf - -C "$tmp/tree/$name"
  names+=("$name")
done
hits=$(cd "$tmp/tree" && LC_ALL=C grep -rlE -e '-----BEGIN [A-Z ]*PRIVATE KEY-----' -e '(ghp|gho|ghs|ghu|github_pat)_[A-Za-z0-9_]{30,}' -e 'sk-[A-Za-z0-9_-]{32,}' -e 'AKIA[0-9A-Z]{16}' -e 'xox[abpr]-[A-Za-z0-9-]{20,}' -e 'AIza[0-9A-Za-z_-]{35}' -e '(sk|rk)_live_[A-Za-z0-9]{20,}' . || true)
[ -z "$hits" ] || { printf 'NOTHING SENT. These files look like they hold a key:\n%s\nLook at them, then leave that skill out or clean a copy.\n' "$hits" >&2; exit 9; }
export GIT_DIR=$repo GIT_WORK_TREE=$tmp/tree GIT_INDEX_FILE=$tmp/index; remote=${MAIL_REMOTE:-origin}
parent=$(git ls-remote "$remote" "refs/heads/skills/$batch" | cut -f1)
if [ -n "$parent" ]; then git fetch -q "$remote" "refs/heads/skills/$batch"; git read-tree "$parent"; else git read-tree --empty; fi
cd "$tmp/tree"
for name in "${names[@]}"; do git rm -r -q --cached --ignore-unmatch -- "$name"; git add -f -- "$name"; done
commit=$(git commit-tree "$(git write-tree)" ${parent:+-p "$parent"} -m "skills: ${names[*]}")
git push -q "$remote" "$commit:refs/heads/skills/$batch" 2>"$tmp/err" || { echo "PUSH REFUSED: $(cat "$tmp/err")" >&2; exit 8; }
echo "Paste into the brief, right after the first line:"
echo "Skills for this job. From the hub checkout run: git fetch -q origin skills/$batch && mkdir -p /tmp/skills && git archive FETCH_HEAD | tar -x -C /tmp/skills"
echo "Then read each of these before you start, and what it points to for your task:"
for name in "${names[@]}"; do echo "- /tmp/skills/$name/SKILL.md"; done
