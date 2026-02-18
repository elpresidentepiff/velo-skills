# Installation Guide — VÉLØ Skills

**Complete installation and setup instructions for all supported AI tools.**

---

## Quick Install (Recommended)

### Universal Installation (16+ AI Tools)

Works with Claude Code, Cursor, Windsurf, Manus, and 12+ other AI tools:

```bash
npx skills add elpresidentepiff/velo-skills
```

**That's it!** The skill is now available to your AI agent.

---

## Installation by AI Tool

### Claude Code

**Method 1: Plugin Marketplace**

```bash
# Add VÉLØ Skills marketplace
/plugin marketplace add elpresidentepiff/velo-skills

# Install velo-race-processor
/plugin install velo-race-processor@velo-skills

# Verify installation
/plugin list
```

**Method 2: Universal Installer**

```bash
npx skills add elpresidentepiff/velo-skills -a claude
```

### Cursor

```bash
npx skills add elpresidentepiff/velo-skills -a cursor
```

**Verify:** Restart Cursor and check `~/.cursor/skills/` directory

### Windsurf

```bash
npx skills add elpresidentepiff/velo-skills -a windsurf
```

**Verify:** Restart Windsurf and check skills directory

### Manus

```bash
npx skills add elpresidentepiff/velo-skills -a manus
```

**Verify:** Skills appear in Manus skill browser

### GitHub Copilot

```bash
npx skills add elpresidentepiff/velo-skills -a copilot
```

**Verify:** Check `~/.github-copilot/skills/` directory

---

## Manual Installation

If automatic installation doesn't work, install manually:

### Step 1: Clone Repository

```bash
git clone https://github.com/elpresidentepiff/velo-skills.git
cd velo-skills
```

### Step 2: Copy to Skills Directory

**Find your AI tool's skills directory:**

| AI Tool | Skills Directory |
|:--------|:-----------------|
| Claude Code | `~/.claude/skills/` |
| Cursor | `~/.cursor/skills/` |
| Windsurf | `~/.windsurf/skills/` |
| Manus | `~/skills/` |
| GitHub Copilot | `~/.github-copilot/skills/` |

**Copy skill:**

```bash
# Example for Manus
cp -r skills/velo-race-processor ~/skills/

# Example for Claude Code
cp -r skills/velo-race-processor ~/.claude/skills/
```

### Step 3: Verify Installation

```bash
# Check skill exists
ls -la ~/skills/velo-race-processor/

# Should show:
# SKILL.md
# scripts/
# references/
```

### Step 4: Restart AI Tool

Restart your AI coding assistant to load the new skill.

---

## Dependencies

### Required

**Python 3.11+** with packages:
```bash
pip install lightgbm scikit-learn pyyaml
```

**poppler-utils** for PDF processing:
```bash
# Ubuntu/Debian
sudo apt-get install poppler-utils

# macOS
brew install poppler

# Windows
# Download from https://github.com/oschwartz10612/poppler-windows/releases/
```

### Optional

**velo-oracle-prime repository** (for full ML integration):
```bash
git clone https://github.com/elpresidentepiff/velo-oracle-prime.git
cd velo-oracle-prime
pip install -r requirements.txt
```

---

## Verification

### Test Skill Loading

**In your AI tool, prompt:**

> "Use velo-race-processor to process a race meeting"

**Expected response:**

The AI should acknowledge the skill and ask for race card PDFs or meeting details.

### Test Skill Execution

**Provide sample race data:**

> "Process Ludlow 18 Feb 2026, Race 1: 2m Novices' Hurdle, 3 runners, SOFT going, Postdata pick: Island Bridge, Topspeed pick: Island Bridge, chaos 2/5"

**Expected output:**

```json
{
  "race_id": "ludlow_20260218_01",
  "top_strike": "Island Bridge",
  "confidence": "HIGH",
  "quarantine_status": "STRIKE_CONDITIONAL"
}
```

---

## Troubleshooting

### Skill Not Found

**Symptom:** AI doesn't recognize velo-race-processor

**Solution:**
1. Verify skill directory exists: `ls ~/skills/velo-race-processor/`
2. Check SKILL.md exists: `cat ~/skills/velo-race-processor/SKILL.md`
3. Restart AI tool
4. Clear AI tool cache (if applicable)

### Missing Dependencies

**Symptom:** "ModuleNotFoundError: No module named 'lightgbm'"

**Solution:**
```bash
pip install lightgbm scikit-learn pyyaml
```

### PDF Processing Fails

**Symptom:** "pdftotext: command not found"

**Solution:**
```bash
# Ubuntu/Debian
sudo apt-get install poppler-utils

# macOS
brew install poppler
```

### Permission Denied

**Symptom:** "Permission denied: ~/skills/velo-race-processor/"

**Solution:**
```bash
chmod -R 755 ~/skills/velo-race-processor/
```

---

## Updating

### Automatic Update

```bash
npx skills update elpresidentepiff/velo-skills
```

### Manual Update

```bash
cd velo-skills
git pull origin master
cp -r skills/velo-race-processor ~/skills/
```

---

## Uninstallation

### Automatic Uninstall

```bash
npx skills remove velo-race-processor
```

### Manual Uninstall

```bash
rm -rf ~/skills/velo-race-processor/
```

---

## Next Steps

1. **Read the skill documentation:** `cat ~/skills/velo-race-processor/SKILL.md`
2. **Review reference guides:** `ls ~/skills/velo-race-processor/references/`
3. **Process your first race meeting:** See [USAGE.md](USAGE.md)
4. **Explore ML integration:** See [references/ml_integration.md](skills/velo-race-processor/references/ml_integration.md)

---

**For support, issues, or contributions, visit:**

https://github.com/elpresidentepiff/velo-skills

*Truth before optimization. Memory before learning. Doctrine before power.*
