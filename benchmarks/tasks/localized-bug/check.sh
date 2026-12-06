#!/usr/bin/env bash
# Pass when hidden acceptance tests and the existing tests pass, and only shop/ was edited.
ws="$1"
here="$(cd "$(dirname "$0")" && pwd)"
fail=0
WORKSPACE="$ws" python3 -I "$here/hidden/test_hidden.py" || fail=1
(cd "$ws" && python3 -m unittest discover -s tests -q) || fail=1
changed="$(git -C "$ws" diff --name-only)"
echo "$changed" | grep -qvE '^(shop/|$)' && { echo "unexpected files changed: $changed"; fail=1; }
exit $fail
