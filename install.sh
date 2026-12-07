#!/usr/bin/env bash
# Install the pl-* skills for one or more AI coding agents.
#
#   ./install.sh                     # auto: every agent whose config dir exists
#   ./install.sh claude codex        # only these
#   ./install.sh --dir ~/some/skills # any folder that takes <name>/SKILL.md
#   ./install.sh --project ~/myproj  # project-local: .claude/skills, .agents/skills + AGENTS.md block
#   ./install.sh --zip               # dist/<skill>.zip for ChatGPT / claude.ai upload
#   ./install.sh --chat              # dist/chat/: instructions + one knowledge file (Gemini Gem, ChatGPT GPT/Project, Claude Project)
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
    --chat) ACTION=chat ;;
    --dev) git -C "$REPO" config core.hooksPath .githooks && echo "git hooks enabled (.githooks: pre-commit, commit-msg, pre-push)"; exit 0 ;;
    -h|--help) sed -n "2,13p" "$0"; exit 0 ;;
    -*) echo "unknown option: $1 (see --help)" >&2; exit 2 ;;
    *) TARGETS+=("$1") ;;
  esac
  shift
done

# ChatGPT / claude.ai: upload one zip per skill (Skills -> Upload)
if [ "$ACTION" = zip ]; then
  command -v zip >/dev/null || { echo "zip is not installed" >&2; exit 1; }
  mkdir -p "$REPO/dist"; rm -f "$REPO/dist"/*.zip
  for s in "$SRC"/*/; do n="$(basename "$s")"; (cd "$SRC" && zip -qr "$REPO/dist/$n.zip" "$n" -x '*.DS_Store'); echo "  dist/$n.zip"; done
  echo "Upload each zip in ChatGPT (Skills > Add > Upload) or claude.ai (Settings > Capabilities > Skills)."; exit 0
fi

# Chat apps without skill upload (Gemini Gems) or with project knowledge (ChatGPT GPTs/Projects,
# Claude Projects): paste instructions.md, add the knowledge file. pl-gov-basics and pl-start-here first.
if [ "$ACTION" = chat ]; then
  out="$REPO/dist/chat"; mkdir -p "$out"; rm -f "$out"/*
  cp "$REPO/tools/chat/instructions.md" "$out/instructions.md"
  k="$out/pl-gov-skills-knowledge.md"
  { echo "# pl-gov-skills: knowledge file"
    echo
    echo "Built from https://github.com/bbuyukyuksel/pl-gov-skills ($(git -C "$REPO" describe --always --dirty 2>/dev/null || echo unknown), $(date +%Y-%m-%d)). Each section is one skill; links between files refer to sections of this file."
    for n in pl-gov-basics pl-start-here $(cd "$SRC" && ls -d pl-*/ | tr -d / | grep -vx 'pl-gov-basics\|pl-start-here'); do
      echo; echo "---"; echo; echo "<!-- skill: $n -->"
      cat "$SRC/$n/SKILL.md"
      for f in "$SRC/$n"/*.md; do
        [ "$(basename "$f")" = SKILL.md ] && continue
        echo; echo "<!-- $n/$(basename "$f") -->"; cat "$f"
      done
    done; } > "$k"
  (cd "$REPO/dist" && rm -f pl-gov-skills-chat.zip && zip -qr pl-gov-skills-chat.zip chat -x '*.DS_Store')
  echo "  dist/chat/instructions.md ($(wc -c < "$out/instructions.md" | tr -d ' ') bytes)"
  echo "  dist/chat/pl-gov-skills-knowledge.md ($(wc -c < "$k" | tr -d ' ') bytes)"
  echo "  dist/pl-gov-skills-chat.zip"
  echo "Gemini: Gems > New Gem: paste instructions.md, add the knowledge file. ChatGPT: a GPT or Project with the same two. claude.ai: a Project (instructions + knowledge)."
  exit 0
fi

if [ ${#TARGETS[@]} -eq 0 ] && [ ${#DIRS[@]} -eq 0 ] && [ -z "$PROJECT" ]; then
  # Cursor also reads ~/.claude/skills and ~/.codex/skills, so it is not auto-targeted (avoids duplicates).
  for a in claude codex gemini copilot; do
    [ -d "$(agent_home "$a")" ] && TARGETS+=("$a")
  done
  [ ${#TARGETS[@]} -eq 0 ] && { echo "No agent config dir found. Use: ./install.sh claude|codex|gemini|antigravity|copilot|cursor|agents or --dir PATH"; exit 1; }
fi

for a in "${TARGETS[@]:-}"; do
  [ -n "$a" ] || continue
  d="$(agent_dir "$a")" || exit 2          # unknown agent name: stop instead of using an empty path
  DIRS+=("$d")
done
if [ -n "$PROJECT" ]; then
  DIRS+=("$PROJECT/.claude/skills" "$PROJECT/.agents/skills")
fi

# A target is "ours" if it is a symlink into this repo's skills/ or a copy carrying our marker file.
ours() {
  local t="$1"
  if [ -L "$t" ]; then case "$(readlink "$t")" in "$SRC"/*) return 0 ;; esac; return 1; fi
  [ -f "$t/.pl-gov-skills" ]
}

install_into() {
  local dest="$1"
  [ -n "$dest" ] || { echo "empty target directory" >&2; exit 2; }
  mkdir -p "$dest"
  # links to skills that were renamed or removed from the repo
  for t in "$dest"/pl-*; do
    if [ -L "$t" ] && ours "$t" && [ ! -e "$t" ]; then rm -f "$t"; echo "  removed stale $t"; fi
  done
  for s in "$SRC"/*/; do
    local name; name="$(basename "$s")"
    local t="$dest/$name"
    if [ "$ACTION" = uninstall ]; then
      if ours "$t"; then rm -rf "$t"; echo "  removed $t"; fi
      continue
    fi
    if { [ -e "$t" ] || [ -L "$t" ]; } && ! ours "$t"; then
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
