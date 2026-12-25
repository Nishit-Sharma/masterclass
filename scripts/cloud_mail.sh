#!/usr/bin/env bash
# Mail and status for helpers on different machines, over branches of one shared git repo.
# Each agent pushes only its own branch mail/BATCH/NAME, so writers never clash. Waiting costs no model tokens.
#
#   cloud_mail.sh REPO BATCH ME send TO TEXT        send a message (TEXT may be @file); says so when TO has already finished
#        TO may be several names, as a,b,c. Line one is a call (or Note:), detail goes below it. A missing call
#        is pointed out after sending, except for a lead's @file, which is a brief.
#   cloud_mail.sh REPO BATCH ME state WORD [NOTE]   working | ask | blocked | failed | done (NOTE may be @file, such as a report)
#        done is refused, and the mail printed, while there is unread mail for ME
#   cloud_mail.sh REPO BATCH ME wait SECONDS        block until mail for ME arrives, then print it
#   cloud_mail.sh REPO BATCH ME watch SECONDS STALE NAME...
#        block until a NAME finishes, asks, blocks, fails, goes quiet for STALE seconds, or writes to ME.
#        After one finishes it waits MAIL_SETTLE more seconds (default 180) to report others with it.
#        Minutes named in a state note ("full suite, about 40 min") lengthen STALE for that helper.
#        Only mail from the NAMEs is printed, so two watchers in one batch do not take each other's.
#        Mail you send to a finished helper reopens it: its old state stops counting until it sets a new one.
#        After ask, blocked or failed, only mail newer than that state does.
#   cloud_mail.sh REPO BATCH ME status              print every state, the age of each, and who has unread mail for ME
#   cloud_mail.sh REPO BATCH ME about NAME SESSION TITLE
#        record who a helper is, for a status page. Run it from the project. Writes about/NAME on your own branch, one
#        "word: value" per line: title, session, project (its main folder), and thread when the host names one.
#        Run it again to replace the record. A leading [cloud] or [local: ...] and a leading "NAME:" are dropped.
#   cloud_mail.sh REPO BATCH ME about batch TITLE
#        the plain title of the whole batch. Writes the file "batch" on your own branch: title, project, thread.
#   cloud_mail.sh --self-test
#
# REPO is a clone of the shared repo. MAIL_POLL sets seconds between checks, MAIL_REMOTE the remote name.
# Exit codes: 0 news, 3 timeout, 4 shared repo unreachable, 5 done refused, 8 push refused, 64 usage.
set -euo pipefail
usage(){ sed -n '2,28p' "$0" | sed 's/^# \{0,1\}//'; exit 64; }

self_test(){
  local d me out rc; me="$(cd "$(dirname "$0")" && pwd)/$(basename "$0")"; d=$(mktemp -d); trap "rm -rf '$d'" EXIT; export MAIL_POLL=1
  export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.invalid
  ok(){ echo "ok   $1"; }; bad(){ echo "FAIL $1: $2"; exit 1; }
  git init -q --bare "$d/hub.git"; git init -q "$d/seed"; git -C "$d/seed" commit -q --allow-empty -m seed; git -C "$d/seed" push -q "$d/hub.git" HEAD:refs/heads/main
  for n in lead a b c; do git clone -q -b main "$d/hub.git" "$d/$n"; done
  m(){ local w=$1; shift; "$me" "$d/$w" t "$w" "$@"; }
  printf 'line one\nline two\n' >"$d/brief"; m lead send a "@$d/brief"; out=$(m a wait 10); case $out in *"line two"*) ok "brief from a file arrives whole";; *) bad brief "$out";; esac
  rc=0; m a wait 1 >/dev/null || rc=$?; [ $rc = 3 ] && ok "a message is delivered once" || bad once "rc $rc"
  (for i in 1 2 3 4 5; do m a send c "a$i"; done) & (for i in 1 2 3 4 5; do m b send c "b$i"; done) & wait
  out=$(m c wait 10); [ "$(echo "$out" | grep -c '^from ')" = 10 ] && ok "ten messages from two senders at once" || bad concurrent "$out"
  m a wait 1 >/dev/null || true; m b wait 1 >/dev/null || true; m a state done 'first one'; m b state working; out=$(MAIL_SETTLE=1 m lead watch 20 60 a b)
  case $out in *"a done first one"*"still working: b"*) ok "one finished helper wakes the lead";; *) bad one "$out";; esac
  (sleep 3; m b state done 'all set') & out=$(MAIL_SETTLE=1 m lead watch 20 60 a b); wait
  case $out in *"first one"*) bad repeat "$out";; *"b done all set"*"every helper is done or failed"*) ok "a report is printed once, and the end of the batch is named";; *) bad batch "$out";; esac
  m a state working; m b state working; m a state done; (sleep 2; m b state done) & out=$(MAIL_SETTLE=8 m lead watch 20 60 a b); wait
  case $out in *"a done"*"b done"*) ok "helpers finishing close together share one wake";; *) bad settle "$out";; esac
  m b state ask 'which port'; out=$(m lead watch 20 60 a b); case $out in *"b ask which port"*) ok "watch wakes for a question";; *) bad ask "$out";; esac
  m b state working; m b send lead 'Red light: test'; out=$(m lead watch 20 60 a b); case $out in *"Red light: test"*) ok "watch wakes for mail";; *) bad mail "$out";; esac
  out=$(m lead watch 20 2 a b); case $out in *"b quiet since: working"*) ok "watch reports a quiet helper";; *) bad quiet "$out";; esac
  m b state working 'full suite, about 40 min'; sleep 3; rc=0; out=$(m lead watch 3 1 b) || rc=$?; [ $rc = 3 ] && ok "announced minutes hold back the quiet alarm" || bad minutes "$rc $out"
  m c send lead 'from c'; m b send lead 'from b'; out=$(m lead watch 10 600 b); case $out in *"from c: from c"*) bad others "$out";; *"from b: from b"*) ok "watch leaves other helpers' mail alone";; *) bad own "$out";; esac
  out=$(m lead status); case $out in *"unread mail from c: 1"*) ok "status names unread mail";; *) bad unread "$out";; esac
  out=$(m lead watch 20 2 ghost); case $out in *"ghost quiet since: never started"*) ok "watch reports a helper that never started";; *) bad ghost "$out";; esac
  [ -z "$(git -C "$d/a" status --porcelain)" ] && [ "$(git -C "$d/a" branch --show-current)" = main ] && ok "working tree untouched" || bad tree dirty
  m b state done; out=$(m lead send b 'one more fix'); case $out in *"b HAS FINISHED"*) ok "send says when the helper has finished";; *) bad sent "$out";; esac
  sleep 3; out=$(m lead watch 20 2 a b); case $out in *"b quiet since: no new state since your mail"*) ok "a fix request reopens a finished helper";; *) bad reopen "$out";; esac
  rc=0; out=$(m lead watch 20 2 b) || rc=$?; case $out in *"b quiet since"*) ok "a stuck helper is reported again";; *) bad again "$rc $out";; esac
  printf 'PASS\nrow two\n' >"$d/report"; rc=0; out=$(m b state done "@$d/report") || rc=$?; case "$rc $out" in 5*"one more fix"*) ok "done is refused while mail is unread";; *) bad refuse "$rc $out";; esac
  m b state done "@$d/report"; out=$(m lead watch 20 60 a b); case $out in *"row two"*) ok "the report arrives with done";; *) bad report "$out";; esac
  for i in 1 2 3 4; do m c send a "p$i" & done; wait; for i in 5 6 7; do m c send a "p$i"; done; mkdir "$d/a/sub"; out=$(cd "$d/a/sub" && "$me" . t a wait 10); rmdir "$d/a/sub"
  [ "$(echo "$out" | grep -c '^from c')" = 7 ] && [ "$(echo "$out" | tail -3 | cut -d: -f2 | tr -d ' \n')" = p5p6p7 ] && ok "parallel sends survive, in order, read from a subfolder" || bad parallel "$out"
  m b state working; m c state working; out=$(m a send b,c "$(printf 'Red light: types moved\ndetail below')"); [ -z "$out" ] && case "$(m b wait 10)$(m c wait 10)" in *"detail below"*"detail below"*) true;; *) false;; esac && ok "one message reaches several names, detail and all" || bad several "$out"
  out=$(m a send b 'types moved'); case $out in *"no call"*) ok "a missing call is pointed out";; *) bad call "$out";; esac
  m lead about batch 'Self test'
  out=$(m a send b "I’m leaving: api.ts"; m a send b 'Re hit: round 2 of 2'; m a send b 'Clear: api.ts at abc1'; m a send b 'Info: which port'; m a send b '**Note:** x'; m lead send b "@$d/brief"); [ -z "$out" ] && ok "calls and briefs pass without a remark" || bad quiet-call "$out"
  out=$(m lead send b 'Notes on types'); case $out in *"no call"*) ok "a word that only looks like a call is not one";; *) bad lookalike "$out";; esac
  for w in ask blocked failed; do m lead send "s$w" "@$d/brief"; sleep 1; m "a" send lead 'Info: x' >/dev/null; git clone -q -b main "$d/hub.git" "$d/s$w"; m "s$w" state $w stuck; out=$(m lead watch 3 60 "s$w") || true
    case $out in *"s$w $w stuck"*) ok "$w is reported though older mail is unread";; *) bad "unread-$w" "$out";; esac; done
  m lead send sask 'Info: use 8080'; rc=0; out=$(m lead watch 2 60 sask) || rc=$?; [ $rc = 3 ] && ok "an answered question is not reported again" || bad answered "$rc $out"
  for n in '2 hours=120' 'about 1.5 h=90' '1 hour 30 min=90' '40min=40' '10 min, then 25 minutes=25' '30 minor fixes, 12 hits='; do [ "$(sed -n '/^minutes()/,/^}/p' "$me" | { cat; printf 'minutes "$1"\n'; } | bash -s -- "${n%=*}")" = "${n##*=}" ] || bad times "$n"; done; ok "hours and minutes in a note are read"
  git init -q "$d/my app"; git -C "$d/my app" commit -q --allow-empty -m x; git -C "$d/my app" worktree add -q "$d/tree-7" 2>/dev/null
  (cd "$d/tree-7" && T3CODE_THREAD_ID=th-1 "$me" "$d/lead" t lead about b cse_1 'Old name' && T3CODE_THREAD_ID=th-1 "$me" "$d/lead" t lead about b cse_2 "$(printf 'Fix: dates\nsession: fake')")
  out=$(git -C "$d/hub.git" show mail/t/lead:about/b); [ "$out" = "$(printf 'title: Fix: dates session: fake\nsession: cse_2\nproject: my app\nthread: th-1')" ] && ok "a record says who a helper is, and the last one counts" || bad about "$out"
  (cd "$d" && env -u T3CODE_THREAD_ID "$me" "$d/lead" t lead about c cse_3 'No project'); out=$(git -C "$d/hub.git" show mail/t/lead:about/c); [ "$out" = "$(printf 'title: No project\nsession: cse_3')" ] && ok "unknown project and thread are left out" || bad about-bare "$out"
  (cd "$d/tree-7" && T3CODE_THREAD_ID=th-1 "$me" "$d/lead" t lead about batch '[cloud] Mail review'); out=$(git -C "$d/hub.git" show mail/t/lead:batch); [ "$out" = "$(printf 'title: Mail review\nproject: my app\nthread: th-1')" ] && ok "a batch has its own title" || bad about-batch "$out"
  m lead about n1 cse_5 '[local: needs the app] n1: Check sign-in'; out=$(git -C "$d/hub.git" show mail/t/lead:about/n1 | head -1); [ "$out" = 'title: Check sign-in' ] && ok "labels and codes are dropped from a title" || bad about-plain "$out"
  rc=0; m lead about n1 cse_5 '[cloud] ' 2>/dev/null >&2 || rc=$?; [ $rc = 64 ] && ok "an empty title is refused" || bad about-empty "$rc"
  out=$(m lead watch 1 60 n1 n2 2>&1) || true; case $out in *"NO TITLE YET: n2."*) ok "a helper without a title is pointed out";; *) bad untitled "$out";; esac
  out=$(m lead watch 1 60 n1 n2 2>&1) || true; case $out in *"NO TITLE"*) bad untitled-twice "$out";; *) ok "and only once";; esac
  out=$("$me" "$d/lead" t2 lead send n1 "@$d/brief"; "$me" "$d/lead" t2 lead about batch 'Second'; "$me" "$d/lead" t2 lead send n1 "@$d/brief"); [ "$(printf '%s\n' "$out" | grep -c 'NO BATCH TITLE')" = 1 ] && ok "a batch without a title is pointed out" || bad untitled-batch "$out"
  rc=0; m lead about ../state cse_4 x 2>/dev/null >&2 || rc=$?; [ $rc = 64 ] && ok "a name that is a path is refused" || bad about-path "$rc"
  git -C "$d/lead" remote set-url origin "$d/none"; rc=0; out=$(m lead watch 30 1 a b) || rc=$?; [ $rc = 4 ] && ok "offline is reported as offline" || bad offline "rc $rc $out"
  echo "self-test passed"; }

[ "${1:-}" = --self-test ] && { self_test; exit 0; }
[ $# -ge 4 ] || usage
repo=$1 batch=$2 me=$3 cmd=$4; shift 4
project=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null || true); project=${project%/.git} project=${project##*/}; cd "$repo"
remote=${MAIL_REMOTE:-origin}; box="$(git rev-parse --absolute-git-dir)/cloud-mail/$batch/$me"; mkdir -p "$box"; touch "$box/seen" "$box/told"
got=refs/cloud-mail/$batch own=refs/cloud-mail-own/$batch/$me fails=0
export GIT_TERMINAL_PROMPT=0 GIT_HTTP_LOW_SPEED_LIMIT=1 GIT_HTTP_LOW_SPEED_TIME=30

put(){ # pairs of path and text: commit to our own branch without touching the working tree or index
  local ix="$box/index" p c i n=0; until mkdir "$box/lock" 2>/dev/null; do n=$((n+1)); [ -z "$(find "$box/lock" -maxdepth 0 -mmin +2 2>/dev/null)" ] || rmdir "$box/lock" 2>/dev/null || true; [ $n -lt 60 ] || { echo "SEND LOCKED: $box/lock" >&2; exit 8; }; sleep 1; done; trap 'rmdir "$box/lock"' EXIT; p=$(git rev-parse -q --verify "$own" || true)
  if [ -z "$p" ]; then git fetch -q "$remote" "refs/heads/mail/$batch/$me:$own" 2>"$box/err" || { c=0; git ls-remote --exit-code "$remote" "refs/heads/mail/$batch/$me" >/dev/null 2>&1 || c=$?; [ $c = 2 ] || { echo "CANNOT READ YOUR MAIL BRANCH, try again: $(head -1 "$box/err")" >&2; exit 4; }; }; p=$(git rev-parse -q --verify "$own" || true); fi
  local f no first=$1; no=$(printf %06d "$(git rev-list --count "$p" 2>/dev/null || echo 0)") # numbered, so mail arrives in order
  rm -f "$ix"; export GIT_INDEX_FILE=$ix; if [ -n "$p" ]; then git read-tree "$p"; else git read-tree --empty; fi
  while [ $# -ge 2 ]; do f=$1; case $f in */) f=$f$no;; esac; git update-index --add --cacheinfo "100644,$(printf '%s\n' "$2" | git hash-object -w --stdin),$f"; shift 2; done
  c=$(git commit-tree "$(git write-tree)" ${p:+-p "$p"} -m "$me: $first"); unset GIT_INDEX_FILE; git update-ref "$own" "$c"
  for i in 1 2 3 4; do git push -q "$remote" "$c:refs/heads/mail/$batch/$me" 2>"$box/err" && return 0; sleep "$i"; done
  echo "PUSH REFUSED: $(cat "$box/err")" >&2; exit 8; }
pull(){ # a failed fetch is reported as such, never mistaken for a quiet helper
  until git fetch -q "$remote" "+refs/heads/mail/$batch/*:$got/*" 2>"$box/err"; do fails=$((fails+1))
    [ "$fails" -ge 6 ] && { echo "CANNOT REACH THE SHARED REPO: $(head -1 "$box/err")"; exit 4; }; sleep "${MAIL_POLL:-5}"; done; fails=0; }
mail(){ # print unread mail for ME, only from the names given if any; success when there was some
  local b f k hit=1 only=" $* "; while read -r b; do [ $# = 0 ] || case $only in *" ${b#"$got"/} "*) ;; *) continue;; esac; while read -r f; do k="${b#"$got"/} $f"; grep -qxF "$k" "$box/seen" && continue
    echo "from ${b#"$got"/}: $(git show "$b:$f")"; echo "$k" >>"$box/seen"; hit=0
  done < <(git ls-tree -r --full-tree --name-only "$b" "to/$me/" 2>/dev/null); done < <(git for-each-ref --format='%(refname)' "$got/"); return $hit; }
state_of(){ git show "$got/$1:state" 2>/dev/null || true; }
missed(){ # success when NAME had not read all of our mail at its last state; older helpers publish no list, so compare times
  local f list; if list=$(git show "$got/$1:read" 2>/dev/null); then while read -r f; do printf '%s\n' "$list" | grep -xF "$me $f" >/dev/null || return 0; done < <(git ls-tree -r --full-tree --name-only "$own" "to/$1/" 2>/dev/null); return 1; fi; [ "$2" -gt "$3" ]; }
unread(){ local b f n; git for-each-ref --format='%(refname)' "$got/" | while read -r b; do n=0; while read -r f; do grep -qxF "${b#"$got"/} $f" "$box/seen" || n=$((n+1)); done < <(git ls-tree -r --full-tree --name-only "$b" "to/$me/" 2>/dev/null); [ $n = 0 ] || echo "unread mail from ${b#"$got"/}: $n"; done; }
called(){ # success when line one opens with a call from delegation.md, or Note
  printf '%s\n' "$1" | head -1 | LC_ALL=C grep -qiE "^[^a-z]*(chicken|bingo|gary|feather|bonkar|bonk|ethan|anchor|rotate|re[ -]?hit|clear|info|i have you|i[^a-z]+m leaving|dropping cover|gap|job done|(red|yellow|green) light|note)([^a-z]|$)"; }
minutes(){ # longest time a note names on line one, in minutes; "1 hour 30 min" counts as 90
  printf '%s\n' "$1" | head -1 | awk '{ s=tolower($0) " "; best=0; hour=0
    while (match(s, /[0-9]+(\.[0-9]+)?[ -]?(hours?|hrs?|h|minutes?|mins?)[^a-z]/)) {
      gap=substr(s, 1, RSTART-1); hit=substr(s, RSTART, RLENGTH); s=substr(s, RSTART+RLENGTH); n=hit+0
      if (hit ~ /[0-9][ -]?h/) { n=n*60; hour=n } else { if (hour && gap ~ /^( |and)*$/) n+=hour; hour=0 }
      if (n>best) best=n }
    if (best) printf "%d\n", best }'
}

case $cmd in
  send) [ $# = 2 ] || usage; t=$2; case $t in @*) t=$(cat "${t#@}");; esac
    names=$(printf '%s\n' "$1" | tr ', ' '\n\n' | grep . | sort -u) || usage; set -- "$2"; brief=; case "$me $1" in "lead @"*) brief=1;; esac; pairs=() ended=
    for h in $names; do git fetch -q "$remote" "+refs/heads/mail/$batch/$h:$got/$h" 2>/dev/null || true; s=$(state_of "$h"); case ${s#* } in done*) ended="$ended $h";; esac; pairs+=("to/$h/" "$t"); done
    put "${pairs[@]}"
    for h in $ended; do echo "$h HAS FINISHED and may not see this. Its lead has to wake it (cloud-helpers.md, Waking a helper) or start a fresh one."; done
    [ -z "$brief" ] || git cat-file -e "$own:batch" 2>/dev/null || echo "NO BATCH TITLE YET. Name it from the project, so a status page can show it: cloud_mail.sh $PWD $batch $me about batch '<plain title>'"
    [ -n "$brief" ] || called "$t" || echo "SENT, but line one has no call. Start the next one with a call such as Red light: or I have you:, or Note: when none fits, and put detail below that line.";;
  state) case ${1:-} in working|ask|blocked|failed|done) w=$1; shift; t=$*; case $t in @*) t=$(cat "${t#@}");; esac
      if [ "$w" = done ]; then pull; if mail; then echo "NOT SET TO DONE: handle the mail above, then set the state again." >&2; exit 5; fi; fi; put state "$(date -u +%s) $w${t:+ $t}" read "$(cat "$box/seen")";; *) usage;; esac;;
  about) case $#$1 in 2batch) at=batch s=;; 3*) at=about/$1 s=$2;; *) usage;; esac; case $1$s in *[!A-Za-z0-9._-]*) usage;; esac
    t=$(printf '%s' "${!#}" | tr -s '\n\r\t' '   ' | sed -E 's/^ *\[(cloud|local)[^]]*\] *//'); t=${t#"$1: "}; [ -n "${t// /}" ] || usage
    put "$at" "title: $t${s:+
session: $s}${project:+
project: $project}${T3CODE_THREAD_ID:+
thread: $T3CODE_THREAD_ID}";;
  status) pull; now=$(date +%s); git for-each-ref --format='%(refname)' "$got/" | while read -r b; do n=${b#"$got"/}; s=$(state_of "$n"); [ -z "$s" ] || echo "$n ${s#* } ($(( now-${s%% *} ))s ago)"; done; unread;;
  wait) [ $# = 1 ] || usage; end=$((SECONDS+$1))
    while :; do pull; mail && exit 0; [ $SECONDS -ge $end ] && { echo TIMEOUT; exit 3; }; sleep "${MAIL_POLL:-5}"; done;;
  watch) [ $# -ge 3 ] || usage; end=$((SECONDS+$1)) stale=$2 start=$(date +%s) settle=; shift 2
    n=; for h in "$@"; do git cat-file -e "$own:about/$h" 2>/dev/null || grep -qxF "$h untitled" "$box/told" || { n="$n $h"; echo "$h untitled" >>"$box/told"; }; done
    [ -z "$n" ] || echo "NO TITLE YET:$n. Give each one from the project: cloud_mail.sh $PWD $batch $me about <name> <session ID> '<plain title>'" >&2
    while :; do pull; hit=0 left= fresh=; mail "$@" && hit=1
      for h in "$@"; do s=$(state_of "$h"); if [ -n "$s" ]; then t=${s%% *} w=${s#* }; else t=$start w='never started'; fi; k=; l=$(git log -1 --format=%ct "$own" -- ":(top)to/$h/" 2>/dev/null || true); l=${l:-0}; case $w in done*) ! missed "$h" "$l" "$t" || { [ "$l" -le "$t" ] || t=$l; w="no new state since your mail"; };; *) [ "$l" -le "$t" ] || { t=$l; w="no new state since your mail"; };; esac
        lim=$stale; m=$(minutes "$w"); [ -z "$m" ] || [ "$m" -gt 240 ] || [ $((m*60+600)) -le "$lim" ] || lim=$((m*60+600))
        case $w in done*) grep -qxF "$h done $t" "$box/told" || fresh="$fresh $h"; continue;; ask*|blocked*|failed*) k="$h $w"; id="$h ${s%% *} ${w%%[!a-z]*}";;
          *) [ $(( $(date +%s)-t )) -gt "$lim" ] && { k="$h quiet since: $w"; id="$h quiet $t $(( ($(date +%s)-t)/(lim+1) ))"; };; esac
        case $w in failed*) ;; *) left="$left $h";; esac
        [ -n "$k" ] && ! grep -qxF "$id" "$box/told" && { echo "$k"; echo "$id" >>"$box/told"; hit=1; }; done
      [ -z "$fresh" ] || [ -n "$settle" ] || settle=$((SECONDS+${MAIL_SETTLE:-180}))
      if [ -z "$left" ] || [ $hit = 1 ] || [ $SECONDS -ge $end ] || { [ -n "$settle" ] && [ $SECONDS -ge "$settle" ]; }; then
        for h in $fresh; do s=$(state_of "$h"); echo "$h ${s#* }"; echo "$h done ${s%% *}" >>"$box/told"; hit=1; done
        [ -n "$left" ] || { echo "every helper is done or failed"; exit 0; }
        [ $hit = 0 ] || { echo "still working:$left"; exit 0; }
        [ $SECONDS -lt $end ] || { echo TIMEOUT; exit 3; }; fi
      sleep "${MAIL_POLL:-15}"; done;;
  *) usage;;
esac
