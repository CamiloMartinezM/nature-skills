#!/usr/bin/env bash
# The installer must work where rsync cannot run (Git for Windows ships none) and must leave out
# the same cache files as it does with rsync.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
TMP_DIR=$(mktemp -d)
trap 'rm -rf "$TMP_DIR"' EXIT

# A small checkout of its own, so the test decides which cache files exist.
CHECKOUT="$TMP_DIR/checkout"
SKILL="$CHECKOUT/skills/nature-demo"
mkdir -p "$CHECKOUT/scripts" "$SKILL/scripts/__pycache__" "$SKILL/.pytest_cache" "$SKILL/references"
cp "$REPO_ROOT/scripts/update-codex-skills.sh" "$CHECKOUT/scripts/"
printf '%s\n' '# demo skill' >"$SKILL/SKILL.md"
printf '%s\n' 'print("tool")' >"$SKILL/scripts/tool.py"
printf '%s\n' 'notes' >"$SKILL/references/.hidden-notes.md"
: >"$SKILL/scripts/__pycache__/tool.cpython-312.pyc"
: >"$SKILL/scripts/stale.pyc"
: >"$SKILL/scripts/native.pyd"
: >"$SKILL/.pytest_cache/README.md"
: >"$SKILL/.DS_Store"

# An rsync that cannot run, found before any real one.
FAKE_BIN="$TMP_DIR/fake-bin"
mkdir -p "$FAKE_BIN"
printf '%s\n' '#!/usr/bin/env bash' 'exit 127' >"$FAKE_BIN/rsync"
chmod +x "$FAKE_BIN/rsync"

DEST="$TMP_DIR/skills"
if ! PATH="$FAKE_BIN:$PATH" bash "$CHECKOUT/scripts/update-codex-skills.sh" --dest "$DEST" \
    >"$TMP_DIR/stdout" 2>"$TMP_DIR/stderr"; then
  echo "The installer failed without a working rsync." >&2
  cat "$TMP_DIR/stdout" "$TMP_DIR/stderr" >&2
  exit 1
fi

for kept in SKILL.md scripts/tool.py references/.hidden-notes.md; do
  if [ ! -f "$DEST/nature-demo/$kept" ]; then
    echo "The installed skill is missing $kept." >&2
    exit 1
  fi
done

leftovers=$(find "$DEST" \( -name '__pycache__' -o -name '.pytest_cache' -o -name '.DS_Store' \
    -o -name '*.pyc' -o -name '*.pyd' \))
if [ -n "$leftovers" ]; then
  echo "Cache files were installed:" >&2
  printf '%s\n' "$leftovers" >&2
  exit 1
fi

if ! PATH="$FAKE_BIN:$PATH" bash "$CHECKOUT/scripts/update-codex-skills.sh" --dest "$DEST" --check \
    >"$TMP_DIR/check-stdout" 2>&1; then
  echo "The install did not verify against its source." >&2
  cat "$TMP_DIR/check-stdout" >&2
  exit 1
fi

echo "update-codex-skills without rsync: PASS"
