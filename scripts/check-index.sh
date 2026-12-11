#!/bin/sh
# Check that INDEX.md and the steer's files agree. Run it after you add, rename or remove a
# guidance file or a skill. It exits 1 and names each problem, or exits 0 with "ok".
#
# - Every guidance file and every skill has a row in INDEX.md, so an agent can find it.
# - Every relative link in INDEX.md points to a file that exists.
# - Every skill's `name:` matches its folder, because tools find a skill by that name.
# - Every file that a skill points to (`agent-steer/<path>`) exists.

set -u
cd "$(dirname "$0")/.." || exit 1

status=0
fail() {
  echo "FAIL: $1"
  status=1
}

links=$(grep -o '](\([^)#]*\)' INDEX.md | sed 's/^](//' | sort -u)

for f in spine/*.md ways-of-working/*.md preferences/*.md adoption/*.md exemplars.md skills/*/SKILL.md; do
  [ -e "$f" ] || continue
  printf '%s\n' "$links" | grep -qxF "$f" || fail "$f has no row in INDEX.md"
done

for l in $links; do
  case "$l" in
    http://* | https://*) continue ;;
  esac
  [ -e "$l" ] || fail "INDEX.md links to $l, which does not exist"
done

for s in skills/*/SKILL.md; do
  [ -e "$s" ] || continue
  dir=$(basename "$(dirname "$s")")
  name=$(sed -n 's/^name: *//p' "$s" | head -n 1)
  [ "$name" = "$dir" ] || fail "$s has name '$name', but its folder is '$dir'"
  targets=$(grep -o 'agent-steer/[A-Za-z0-9_./-]*\.md' "$s" | sed 's#^agent-steer/##' | sort -u)
  # A here-document, not a pipe, so that fail() sets status in this shell, not in a subshell.
  while IFS= read -r target; do
    [ -z "$target" ] || [ -e "$target" ] || fail "$s points to $target, which does not exist"
  done <<EOF
$targets
EOF
done

[ "$status" -eq 0 ] && echo "ok"
exit "$status"
