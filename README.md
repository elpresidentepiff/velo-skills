# VÉLØ Skills

**AI Agent Skills for Horse Racing Intelligence and Prediction**

Extend Claude Code, Cursor, Windsurf, and other AI coding assistants with VÉLØ Oracle Prime's proven race processing and prediction capabilities.

[Browse Skills](#included-skills) · [Quick Install](#quick-install) · [Documentation](#documentation--resources)

---

## What are Skills?

Skills are folders of instructions, scripts, and resources that AI agents load dynamically to improve performance on specialized tasks. Each skill is self-contained with a `SKILL.md` file containing instructions and metadata.

For more information about the Agent Skills standard, see [agentskills.io](https://agentskills.io).

---

## Included Skills

| Skill | Description |
|:------|:------------|
| **velo-race-processor** | Batch process horse racing meetings through VÉLØ Oracle engine. Run predictions on multiple races, generate strike recommendations, create SIGMA evaluation reports. Handles Punchestown, Ludlow, Southwell, and other UK/Irish racing venues. |

---

## Quick Install

### Claude Code Plugin Marketplace

Install directly from Claude Code's plugin marketplace:

```bash
# Add the VÉLØ Skills marketplace
/plugin marketplace add elpresidentepiff/velo-skills

# Install velo-race-processor
/plugin install velo-race-processor@velo-skills

# List all available skills
/plugin marketplace list velo-skills
```

### Universal Installation (16+ AI Tools)

Install with one command - works with Claude Code, Cursor, Windsurf, and 12+ other AI tools:

```bash
# Install all skills
npx skills add elpresidentepiff/velo-skills

# Install specific skill
npx skills add elpresidentepiff/velo-skills --skill velo-race-processor

# Install to specific agent
npx skills add elpresidentepiff/velo-skills -a cursor
```

Browse and discover skills at [skills.sh](https://skills.sh) 🎯

---

## Supported AI Tools

VÉLØ Skills work with 16+ AI coding agents via `npx skills add`:

- **Claude Code** - Desktop app for AI-assisted coding
- **Cursor** - AI-first code editor
- **Windsurf** - AI-powered IDE
- **Factory Droid** - AI software engineering agent
- **Manus** - Autonomous general AI agent
- **OpenCode** - Open-source AI coding assistant
- **Codex** - AI code generation tool
- **GitHub Copilot** - AI pair programmer
- **Gemini CLI** - Command-line AI assistant
- **Goose** - Terminal-based AI agent
- **Kilo Code** - Lightweight AI coding tool
- **Roo Code** - AI code assistant
- **Trae** - AI development companion
- And more...

See the [full compatibility list](https://agentskills.io/integrate-skills) for all supported tools.

---

## Documentation & Resources

Explore VÉLØ Skills through multiple channels:

- **[GitHub Repository](https://github.com/elpresidentepiff/velo-oracle-prime)** - Full VÉLØ Oracle Prime codebase
- **[Skills Browser](https://skills.sh)** - Browse and discover all available skills
- **[Agent Skills Standard](https://agentskills.io)** - Learn about the skills specification
- **[Technical Deep Dive](https://github.com/elpresidentepiff/velo-oracle-prime/blob/main/docs/VELO_TECHNICAL_DEEP_DIVE.md)** - Complete ML integration guide

---

## What is VÉLØ Oracle Prime?

VÉLØ is a **multi-layered intelligence system** that combines 61+ feature engines, behavioral analysis, market psychology, and strategic doctrine into a unified decision framework for horse racing prediction.

**Key capabilities:**
- **LightGBM Core Predictor** - 61-feature ML model generating win/top-4 probabilities
- **RPD-C Tagging System** - Rule-based classification (Target/Hold/Prep/Swerve/Eliminate)
- **Quarantine Gates** - Strict uncertainty filters (Q5-Q9)
- **Market Constraint Engine** - BSP drift detection for fake favourites
- **SIGMA Evaluation** - Post-race learning and systematic error correction

**Proven results (18 Feb 2026):**
- 20 races processed across 3 meetings
- 11 strike recommendations (55%)
- 9 quarantines (45% - truth before optimization)
- 67% strike rate on AW, 57% on soft, 43% on heavy

---

## Creating New Skills

See the template in `./template/` directory for the basic structure:

1. Create a folder in `skills/` with your skill name
2. Add a `SKILL.md` file with YAML frontmatter
3. (Optional) Add `scripts/`, `references/`, or `assets/` directories

Required fields in `SKILL.md`:

```yaml
---
name: my-skill-name
description: A clear description of what this skill does and when to use it
---
```

For detailed guidance, check out existing skills or visit the [Agent Skills specification](https://agentskills.io/specification).

---

## Contributing

1. Fork this repository
2. Create a new skill folder in `skills/`
3. Add a `SKILL.md` with proper frontmatter
4. Submit a pull request

---

## License

Apache 2.0

---

## About

**Author:** elpresidentepiff  
**Repository:** [velo-oracle-prime](https://github.com/elpresidentepiff/velo-oracle-prime)  
**Category:** Sports Analytics  
**Tags:** horse-racing, machine-learning, prediction, lightgbm

*Truth before optimization. Memory before learning. Doctrine before power.*
