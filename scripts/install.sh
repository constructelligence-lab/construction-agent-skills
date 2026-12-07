#!/usr/bin/env bash
# Install the construction agent skills.
#
#   curl -fsSL https://raw.githubusercontent.com/constructelligence-lab/construction-agent-skills/main/scripts/install.sh | bash -s -- claude
#
# Targets:
#   claude            ~/.claude/skills            (Claude Code, every project)
#   claude-project    ./.claude/skills            (Claude Code, this project only)
#   codex             ~/.codex/skills             (OpenAI Codex CLI)
#   agents-md         ./construction-skills/ plus an index block in ./AGENTS.md, for agents that read
#                     AGENTS.md but not skill folders (Cursor, Gemini CLI, GitHub Copilot and others)
#   dir PATH          any folder
#
# Options:
#   --only a,b,c      install only these skills (folder names); the finder is always included
#   --dry-run         show what would happen, change nothing
#
# Existing skills with the same name are replaced; nothing else in the target folder is touched.
set -euo pipefail

REPO="constructelligence-lab/construction-agent-skills"
BRANCH="main"
target="${1:-}"
shift || true
dest=""
only=""
dry=0

case "$target" in
  claude) dest="$HOME/.claude/skills" ;;
  claude-project) dest="$PWD/.claude/skills" ;;
  codex) dest="${CODEX_HOME:-$HOME/.codex}/skills" ;;
  agents-md) dest="$PWD/construction-skills" ;;
  dir) dest="${1:?usage: install.sh dir PATH}"; shift ;;
  ""|-h|--help) sed -n '2,20p' "$0" 2>/dev/null || echo "usage: install.sh claude|claude-project|codex|agents-md|dir PATH"; exit 0 ;;
  *) echo "unknown target: $target (try: claude, claude-project, codex, agents-md, dir PATH)" >&2; exit 2 ;;
esac

while [ $# -gt 0 ]; do
  case "$1" in
    --only) only="$2"; shift 2 ;;
    --dry-run) dry=1; shift ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done

# Use the clone this script lives in, or download the repository.
here="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd || true)"
if [ -n "$here" ] && [ -d "$here/../skills" ]; then
  src="$(cd "$here/.." && pwd)"
else
  tmp="$(mktemp -d)"
  trap 'rm -rf "$tmp"' EXIT
  echo "downloading $REPO@$BRANCH"
  curl -fsSL "https://github.com/$REPO/archive/refs/heads/$BRANCH.tar.gz" | tar -xz -C "$tmp"
  src="$(find "$tmp" -mindepth 1 -maxdepth 1 -type d | head -1)"
fi

skills=()
for dir in "$src"/skills/*/; do
  name="$(basename "$dir")"
  if [ -n "$only" ] && [ "$name" != "construction-skill-finder" ] && [[ ",$only," != *",$name,"* ]]; then
    continue
  fi
  skills+=("$name")
done
if [ ${#skills[@]} -eq 0 ]; then
  echo "no skills matched --only $only" >&2
  exit 1
fi

echo "installing ${#skills[@]} skills into $dest"
if [ "$dry" -eq 1 ]; then
  printf '  %s\n' "${skills[@]}"
  exit 0
fi
mkdir -p "$dest"
for name in "${skills[@]}"; do
  rm -rf "${dest:?}/$name"
  cp -R "$src/skills/$name" "$dest/$name"
done

if [ "$target" = "agents-md" ]; then
  begin="<!-- begin:construction-skills -->"
  end="<!-- end:construction-skills -->"
  block="$begin
## Construction skills

When a task matches one of these, read that skill's SKILL.md and follow it. Each one says what to ask
for, the steps, what good output looks like and its guardrails. If unsure which applies, read
construction-skills/construction-skill-finder/SKILL.md first.
"
  for name in "${skills[@]}"; do
    desc="$(sed -n 's/^description: //p' "$dest/$name/SKILL.md" | head -1 | cut -c1-160)"
    block="$block
- \`construction-skills/$name/SKILL.md\` — $desc..."
  done
  block="$block
$end"
  file="$PWD/AGENTS.md"
  if [ -f "$file" ] && grep -q "$begin" "$file"; then
    python3 - "$file" "$begin" "$end" "$block" <<'PY'
import sys
path, begin, end, block = sys.argv[1:]
text = open(path, encoding="utf-8").read()
head, rest = text.split(begin, 1)
_, tail = rest.split(end, 1)
open(path, "w", encoding="utf-8").write(head + block + tail)
PY
  else
    printf '\n%s\n' "$block" >> "$file"
  fi
  echo "updated $file (Gemini CLI: add '@AGENTS.md' to GEMINI.md, or set context.fileName to AGENTS.md)"
fi

echo "done. Try: \"I need to write an RFI about a slab level that doesn't match the drawings\""
