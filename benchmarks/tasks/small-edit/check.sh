#!/usr/bin/env bash
# Pass when exactly one line of config.py changed, to the requested value.
ws="$1"
fail=0
grep -qE '^DEFAULT_TIMEOUT = 45\b' "$ws/config.py" || { echo "DEFAULT_TIMEOUT is not 45"; fail=1; }
[ "$(git -C "$ws" diff --name-only)" = "config.py" ] || { echo "unexpected files changed"; fail=1; }
[ "$(git -C "$ws" diff --numstat | awk '{print $1+$2}')" = "2" ] || { echo "more than one line changed"; fail=1; }
exit $fail
