#!/usr/bin/env bash
#
# install.sh — One-command, zero-API-key-required setup for Astro-Wiki.
#
# Usage:
#   ./install.sh                  # Interactive setup (ADS_API_TOKEN is optional)
#   ./install.sh --yes            # Non-interactive defaults (no API keys required)
#   ./install.sh --no-mcp         # Skip installing mcp-ads-arxiv
#   ./install.sh --no-obsidian    # Skip registering this folder in Obsidian
#   ./install.sh --force          # Overwrite existing .env and raw symlink
#
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
YES=0
NO_MCP=0
NO_OBSIDIAN=0
FORCE=0

usage() {
  cat <<'EOF'
Astro-Wiki Installer (Zero API Keys Required)

Options:
  --yes           Accept defaults without prompting (zero-API-key arXiv mode)
  --no-mcp        Skip installing/configuring mcp-ads-arxiv
  --no-obsidian   Skip registering this folder as an Obsidian vault
  --force         Overwrite existing .env and raw symlink
  -h, --help      Show this help message
EOF
}

for arg in "$@"; do
  case "$arg" in
    --yes|-y) YES=1 ;;
    --no-mcp) NO_MCP=1 ;;
    --no-obsidian) NO_OBSIDIAN=1 ;;
    --force) FORCE=1 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $arg" >&2; usage; exit 1 ;;
  esac
done

echo "=== Astro-Wiki Setup ($SCRIPT_DIR) ==="

# 1. Check Python >= 3.10
if ! command -v python3 >/dev/null 2>&1; then
  echo "error: python3 >= 3.10 is required on PATH." >&2
  exit 1
fi
python3 - <<'EOF'
import sys
if sys.version_info < (3, 10):
    raise SystemExit(f"error: Python >= 3.10 required (found {sys.version.split()[0]})")
print(f"[ok] Python {sys.version.split()[0]}")
EOF

# 2. Check Antigravity CLI (optional if only browsing Obsidian or fetching papers)
if command -v agy >/dev/null 2>&1; then
  echo "[ok] agy CLI found: $(command -v agy)"
else
  echo "[info] 'agy' CLI not found on PATH (only needed for ./start-agy.sh and wiki.py ingest/synthesize)."
fi

# 3. Configure .env (never overwrite an existing .env unless --force)
ENV_FILE="$SCRIPT_DIR/.env"
LIT_DIR="$SCRIPT_DIR"
ADS_TOKEN=""

if [[ -f "$ENV_FILE" && "$FORCE" -eq 0 ]]; then
  echo "[ok] Keeping existing .env (pass --force to regenerate)"
  # Read LIT_CACHE_DIR or NAKEDSUN_LIB if present
  existing_lit=$(python3 - "$ENV_FILE" <<'EOF'
import sys
for line in open(sys.argv[1], encoding="utf-8"):
    s = line.strip()
    if s.startswith("LIT_CACHE_DIR="):
        print(s.split("=", 1)[1].strip().strip("\"'"))
        break
EOF
)
  if [[ -n "${existing_lit:-}" ]]; then
    LIT_DIR="$existing_lit"
  fi
else
  if [[ "$YES" -eq 0 && -t 0 ]]; then
    read -r -p "Local library root [default: $SCRIPT_DIR]: " input_lit || true
    if [[ -n "${input_lit:-}" ]]; then
      LIT_DIR="${input_lit/#\~/$HOME}"
    fi
    echo "NASA ADS API token is OPTIONAL (press Enter to skip; free arXiv API works with zero keys)."
    read -r -p "ADS_API_TOKEN (optional): " input_tok || true
    ADS_TOKEN="${input_tok:-}"
  fi

  cat > "$ENV_FILE" <<EOF
LLM_PROVIDER=agy
AGY_MODEL=gemini-4-hydrogen-high
LIT_CACHE_DIR=$LIT_DIR
ARXIV_CACHE_DIR=~/.cache/arxiv-to-prompt
EOF
  if [[ -n "$ADS_TOKEN" ]]; then
    echo "ADS_API_TOKEN=$ADS_TOKEN" >> "$ENV_FILE"
  else
    echo "# ADS_API_TOKEN=  # Optional: only needed for NASA ADS citation graphs" >> "$ENV_FILE"
  fi
  echo "[ok] Wrote .env (LIT_CACHE_DIR=$LIT_DIR)"
fi

# 4. Create library/ and raw symlink (unless raw already exists and --force not passed)
if [[ -e "$SCRIPT_DIR/raw" || -L "$SCRIPT_DIR/raw" ]]; then
  if [[ "$FORCE" -eq 1 ]]; then
    mkdir -p "$LIT_DIR/library"
    ln -sfn "$LIT_DIR/library" "$SCRIPT_DIR/raw"
    echo "[ok] Updated raw -> $LIT_DIR/library"
  else
    echo "[ok] Keeping existing raw/ pointer"
  fi
else
  mkdir -p "$LIT_DIR/library"
  ln -s "$LIT_DIR/library" "$SCRIPT_DIR/raw"
  echo "[ok] Created raw -> $LIT_DIR/library"
fi

# 5. Optional mcp-ads-arxiv install (works in arXiv-fallback mode with zero API keys)
if [[ "$NO_MCP" -eq 0 ]]; then
  if command -v mcp-ads-arxiv >/dev/null 2>&1; then
    echo "[ok] mcp-ads-arxiv already installed: $(command -v mcp-ads-arxiv)"
  else
    do_install=0
    if [[ "$YES" -eq 1 ]]; then
      do_install=1
    elif [[ -t 0 ]]; then
      read -r -p "Install mcp-ads-arxiv for Stage-1 LaTeX fetching? [Y/n]: " ans || true
      [[ -z "${ans:-}" || "$ans" =~ ^[Yy] ]] && do_install=1
    fi
    if [[ "$do_install" -eq 1 ]]; then
      if [[ "$(uname -s)" == "Darwin" ]] && command -v brew >/dev/null 2>&1; then
        echo "[run] brew tap estevesjh/mcp && brew install mcp-ads-arxiv"
        brew tap estevesjh/mcp && brew install mcp-ads-arxiv || echo "[warn] Homebrew install skipped/failed; built-in 'wiki.py fetch' still works."
      else
        echo "[run] python3 -m pip install --user git+https://github.com/estevesjh/mcp-ads-arxiv.git"
        python3 -m pip install --user git+https://github.com/estevesjh/mcp-ads-arxiv.git || echo "[warn] pip install skipped/failed; built-in 'wiki.py fetch' still works."
      fi
    fi
  fi
fi

# 6. Register as Obsidian vault (with Graph View pre-configured in .obsidian/)
if [[ "$NO_OBSIDIAN" -eq 0 ]]; then
  python3 - "$SCRIPT_DIR" <<'EOF'
import hashlib, json, os, platform, sys, time

vault_path = os.path.abspath(sys.argv[1])
if platform.system() == "Darwin":
    cfg_path = os.path.expanduser("~/Library/Application Support/obsidian/obsidian.json")
else:
    cfg_path = os.path.expanduser("~/.config/obsidian/obsidian.json")

if not os.path.exists(cfg_path):
    print("[info] Obsidian config not found (open this folder via 'Open folder as vault' in Obsidian).")
    sys.exit(0)

with open(cfg_path, encoding="utf-8") as fh:
    data = json.load(fh)
vaults = data.setdefault("vaults", {})
if any(v.get("path") == vault_path for v in vaults.values()):
    print(f"[ok] Already registered in Obsidian: {vault_path}")
    sys.exit(0)

vid = hashlib.sha1(vault_path.encode("utf-8")).hexdigest()[:16]
while vid in vaults:
    vid = hashlib.sha1((vid + "_").encode("utf-8")).hexdigest()[:16]
vaults[vid] = {"path": vault_path, "ts": int(time.time() * 1000)}
with open(cfg_path, "w", encoding="utf-8") as fh:
    json.dump(data, fh, indent=2)
print(f"[ok] Registered Obsidian vault {vid} -> {vault_path}")
EOF
fi

cat <<'EOF'

=== Ready! Next Steps (Zero API Keys Required) ===
1. Browse the pre-compiled 200-paper wiki & Graph View in Obsidian, or launch Antigravity:
     ./start-agy.sh
2. Fetch new arXiv papers into raw/ + .lit_cache.db (no ADS token needed):
     python3 .agents/skills/llm-wiki/scripts/wiki.py fetch 1807.07072 2605.02723
   (or use mcp-ads-arxiv — it also runs in free arXiv fallback mode without ADS_API_TOKEN)
3. Compile new papers into the wiki:
     python3 .agents/skills/llm-wiki/scripts/wiki.py manifest --all
     python3 .agents/skills/llm-wiki/scripts/wiki.py ingest --workers 10
     python3 .agents/skills/llm-wiki/scripts/wiki.py lint
EOF
