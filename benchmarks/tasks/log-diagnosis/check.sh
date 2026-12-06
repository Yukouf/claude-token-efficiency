#!/usr/bin/env bash
# Pass when the answer names the expired certificate and the exit status 3,
# and no tracked file was modified.
ws="$1"; answer="$2"
fail=0
if ! { grep -qiE 'certificat' "$answer" && grep -qiE 'expir' "$answer"; }; then
  echo "root cause (expired certificate) not identified"; fail=1
fi
grep -qiE '(exit|status|code)[^0-9]{0,40}\b3\b|\b3\b[^0-9]{0,20}(exit|status|code)' "$answer" || { echo "exit status 3 not reported"; fail=1; }
[ -z "$(git -C "$ws" status --porcelain --untracked-files=no)" ] || { echo "files were modified"; fail=1; }
exit $fail
