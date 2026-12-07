#!/usr/bin/env bash
# Install the pl-* skills for one or more AI coding agents.
#
#   ./install.sh                     # auto: every agent whose config dir exists
#   ./install.sh claude codex        # only these
#   ./install.sh --dir ~/some/skills # any folder that takes <name>/SKILL.md
#   ./install.sh --project ~/myproj  # project-local: .claude/skills, .agents/skills + AGENTS.md block
#   ./install.sh --zip               # dist/<skill>.zip for ChatGPT / claude.ai upload
#   ./install.sh --copy ...          # copy instead of symlink (default: symlink, so `git pull` updates)
#   ./install.sh --uninstall ...     # remove what this script installed (alias: --disable; --enable = install)
#   ./install.sh --dev               # contributors: enable the privacy/validation git hooks in this clone
#   Claude Code users: prefer the plugin (one toggle for all skills), see README.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$REPO/skills"
MODE=link
ACTION=install
TARGETS=()
DIRS=()
PROJECT=""

agent_dir() {
  case "$1" in
    claude) echo "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills" ;;
    codex)  echo "${CODEX_HOME:-$HOME/.codex}/skills" ;;
    gemini) echo "$HOME/.gemini/skills" ;;
    cursor) echo "$HOME/.cursor/skills" ;;
    copilot) echo "$HOME/.copilot/skills" ;;
    antigravity) echo "$HOME/.gemini/config/skills" ;;
    agents) echo "$HOME/.agents/skills" ;;   # cross-tool convention (Codex, Gemini, Cursor read it)
    *) echo "unknown agent: $1" >&2; return 1 ;;
  esac
}
agent_home() { dirname "$(agent_dir "$1")"; }

while [ $# -gt 0 ]; do
  case "$1" in
    --copy) MODE=copy ;;
    --uninstall|--disable) ACTION=uninstall ;;
    --enable) ACTION=install ;;
    --dir) [ $# -ge 2 ] || { echo "--dir needs a path" >&2; exit 2; }; DIRS+=("$2"); shift ;;
    --project) [ $# -ge 2 ] || { echo "--project needs a path" >&2; exit 2; }; PROJECT="$2"; shift ;;
    --zip) ACTION=zip ;;
    --dev) git -C "$REPO" config core.hooksPath .githooks && echo "git hooks enabled (.githooks: pre-commit, commit-msg, pre-push)"; exit 0 ;;
    -h|--help) sed -n "2,12p" "$0"; exit 0 ;;
    -*) echo "unknown option: $1 (see --help)" >&2; exit 2 ;;
    *) TARGETS+=("$1") ;;
  esac
  shift
done

# ChatGPT / claude.ai: upload one zip per skill (Skills -> Upload)
if [ "$ACTION" = zip ]; then
  mkdir -p "$REPO/dist"; rm -f "$REPO/dist"/*.zip
  for s in "$SRC"/*/; do n="$(basename "$s")"; (cd "$SRC" && zip -qr "$REPO/dist/$n.zip" "$n" -x '*.DS_Store'); echo "  dist/$n.zip"; done
  echo "Upload each zip in ChatGPT (Skills > Add > Upload) or claude.ai (Settings > Capabilities > Skills)."; exit 0
fi

if [ ${#TARGETS[@]} -eq 0 ] && [ ${#DIRS[@]} -eq 0 ] && [ -z "$PROJECT" ]; then
  # Cursor also reads ~/.claude/skills and ~/.codex/skills, so it is not auto-targeted (avoids duplicates).
  for a in claude codex gemini copilot; do
    [ -d "$(agent_home "$a")" ] && TARGETS+=("$a")
  done
  [ ${#TARGETS[@]} -eq 0 ] && { echo "No agent config dir found. Use: ./install.sh claude|codex|gemini|antigravity|copilot|cursor|agents or --dir PATH"; exit 1; }
fi

for a in "${TARGETS[@]:-}"; do [ -n "$a" ] && DIRS+=("$(agent_dir "$a")"); done
if [ -n "$PROJECT" ]; then
  DIRS+=("$PROJECT/.claude/skills" "$PROJECT/.agents/skills")
fi

install_into() {
  local dest="$1"; mkdir -p "$dest"
  for s in "$SRC"/*/; do
    local name; name="$(basename "$s")"
    local t="$dest/$name"
    if [ "$ACTION" = uninstall ]; then
      if [ -L "$t" ] || [ -f "$t/.pl-gov-skills" ]; then rm -rf "$t"; echo "  removed $t"; fi
      continue
    fi
    if [ -e "$t" ] && [ ! -L "$t" ] && [ ! -f "$t/.pl-gov-skills" ]; then
      echo "  skip $t (exists, not ours)"; continue
    fi
    rm -rf "$t"
    if [ "$MODE" = link ]; then ln -s "${s%/}" "$t"; else cp -R "${s%/}" "$t"; touch "$t/.pl-gov-skills"; fi
    echo "  $name -> $t"
  done
}

for d in "${DIRS[@]}"; do echo "[$ACTION] $d"; install_into "$d"; done

# Tools without native skills (Cursor rules, Copilot, Gemini CLI, Aider...) read AGENTS.md.
if [ -n "$PROJECT" ]; then
  f="$PROJECT/AGENTS.md"; start="<!-- pl-gov-skills:start -->"; end="<!-- pl-gov-skills:end -->"
  [ -f "$f" ] && sed -i.bak "/$start/,/$end/d" "$f" && rm -f "$f.bak"
  if [ "$ACTION" = install ]; then
    { echo "$start"; sed -n '/^## Skills/,$p' "$REPO/AGENTS.md" | sed "s#](skills/#]($SRC/#g"; echo "$end"; } >> "$f"
    echo "[install] skill index appended to $f"
  fi
fi
echo "done."
