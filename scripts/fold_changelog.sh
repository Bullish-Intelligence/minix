#!/usr/bin/env bash
# fold_changelog.sh: print the new CHANGELOG.md of a release.
# Usage: scripts/fold_changelog.sh TAG ENTRY_FILE CHANGELOG
#
# The output has the title and the section `## TAG`. The section holds the text of ENTRY_FILE in a code block, then
# the body of `## Unreleased`. The `## Unreleased` heading goes. The older sections follow. CHANGELOG may be absent,
# and it may have no `## Unreleased` section.
set -euo pipefail

[ $# -eq 3 ] || { echo "usage: fold_changelog.sh TAG ENTRY_FILE CHANGELOG" >&2; exit 2; }
tag=$1 entry=$2 changelog=$3

notes= rest=
if [ -f "$changelog" ]; then
  # The command substitution drops the trailing blank lines. The `sed` drops the leading ones.
  notes=$(awk '/^## Unreleased[ \t]*$/ { on = 1; next } /^## / { on = 0 } on' "$changelog" | sed '/./,$!d')
  rest=$(awk '/^# Changelog$/ && !titled { titled = 1; next } /^## Unreleased[ \t]*$/ { skip = 1; next } /^## / { skip = 0 } !skip' "$changelog" | sed '/./,$!d')
fi

echo "# Changelog"
echo
echo "## $tag"
echo
echo '```text'
cat "$entry"
echo '```'
[ -z "$notes" ] || { echo; printf '%s\n' "$notes"; }
[ -z "$rest" ] || { echo; printf '%s\n' "$rest"; }
