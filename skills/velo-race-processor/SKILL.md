---
name: velo-race-processor
description: "Batch process horse racing meetings through VÉLØ Oracle engine. Use for processing race cards from PDFs, running VÉLØ predictions on multiple races, generating strike recommendations, creating SIGMA evaluation reports. Handles Punchestown, Ludlow, Southwell, and other UK/Irish racing venues."
license: Apache-2.0
compatibility: Requires Python 3.11+, LightGBM, scikit-learn, pdftotext (poppler-utils). Designed for Claude Code, Cursor, Windsurf, and Manus. Requires access to velo-oracle-prime repository.
metadata:
  author: elpresidentepiff
  version: "1.0.0"
  repository: https://github.com/elpresidentepiff/velo-oracle-prime
  category: sports-analytics
  tags: horse-racing, machine-learning, prediction, lightgbm
---

# VÉLØ Race Processor

Process horse racing meetings through the VÉLØ Oracle Prime engine to generate strike recommendations and post-race SIGMA evaluations.

---

## When to Use

- User provides race card PDFs for a meeting
- User requests "run VÉLØ engine" or "process races"
- User asks for strike recommendations
- User requests post-race SIGMA evaluation

---

## Quick Start

### 1. Extract Race Data from PDFs

View Postdata summary PDF (`F_0011_XX`) to extract:
- Race number, time, distance, going
- Postdata pick and Topspeed pick
- Number of runners
- Chaos rating (1-5)

### 2. Run VÉLØ Engine

**Check Quarantine Gates** (see [quarantine_gates.md](references/quarantine_gates.md)):
- Q5: Heavy/soft going + 12+ runners → QUARANTINE
- Q6: <5 runners → Conditional
- Q7: Maiden with no form → QUARANTINE
- Q8: Market chaos (ML p_win < 0.10) → QUARANTINE
- Q9: Conflicting picks + high chaos → QUARANTINE or LOW

**Determine Verdict**:
1. Consensus + Low Chaos (≤3) → STRIKE, MEDIUM-HIGH
2. Small Field (<5) → STRIKE, HIGH (if consensus)
3. AW Standard → +1 confidence tier
4. Conflicting Picks → STRIKE, LOW or QUARANTINE
5. High Chaos (≥4) → QUARANTINE

**Assign Confidence** (see [confidence_tiers.md](references/confidence_tiers.md)):
- **HIGH:** Small field + consensus OR AW + consensus + chaos ≤2
- **MEDIUM:** Consensus + chaos ≤3 OR AW + chaos ≤3
- **LOW:** Conflicting picks OR chaos 4 OR soft going
- **NONE:** Quarantined

### 3. Generate Predictions

Save JSON to `/home/ubuntu/velo-oracle-prime/predictions/{meeting}_{date}_race{N}.json`:

```json
{
  "race_id": "ludlow_20260218_01",
  "meeting": "Ludlow",
  "date": "2026-02-18",
  "race_number": 1,
  "time": "14:00",
  "distance": "2m",
  "going": "SOFT",
  "chaos_rating": 2,
  "quarantine_status": "STRIKE_CONDITIONAL",
  "top_strike": "Island Bridge",
  "confidence": "HIGH",
  "postdata_pick": "Island Bridge",
  "topspeed_pick": "Island Bridge"
}
```

### 4. Create Strike Recommendations Report

Generate Markdown report with:
1. Executive Summary
2. Priority Strikes (HIGH confidence)
3. Secondary Strikes (MEDIUM)
4. Tertiary Strikes (LOW)
5. Quarantined Races
6. Key Insights

Convert to PDF: `manus-md-to-pdf results/STRIKE_RECOMMENDATIONS_{DATE}.md results/STRIKE_RECOMMENDATIONS_{DATE}.pdf`

### 5. Commit to GitHub

```bash
cd /home/ubuntu/velo-oracle-prime
git add predictions/ results/
git commit -m "{MEETING} {DATE}: {X} strikes, {Y} quarantines"
git push origin feature/v10-launch
```

---

## Using Process Script

`scripts/process_race_meeting.py` automates batch processing:

```python
from scripts.process_race_meeting import process_meeting

races = [
    {
        "number": 1,
        "time": "14:00",
        "title": "Novices' Hurdle",
        "distance": "2m",
        "going": "SOFT",
        "postdata": "Island Bridge",
        "topspeed": "Island Bridge",
        "runners": 3,
        "chaos_rating": 2,
    },
]

result = process_meeting(
    meeting_name="Ludlow",
    date="2026-02-18",
    pdf_dir="/home/ubuntu/upload",
    output_dir="/home/ubuntu/velo-oracle-prime/predictions",
    races=races
)
```

---

## Key Decision Factors

### Going Conditions

| Going | Strike Rate | Notes |
|:------|:------------|:------|
| AW Standard | 67% | Highest predictability |
| Soft | 57% | S7 suppression active |
| Heavy | 43% | S7 suppression, high chaos |

### Consensus Value

**Consensus (Postdata + Topspeed agree):**
- Average confidence: MEDIUM-HIGH
- Preferred for strikes

**Conflicting picks:**
- Average confidence: LOW
- May quarantine if chaos ≥4

---

## RPD-C Tags

See [rpd_tags.md](references/rpd_tags.md) for complete logic.

- **T (Target):** 4+ positive signals → Consider for strike
- **H (Hold):** 3 positive signals → Backup
- **P (Prep):** Exclude (unless P2 Reactivation with BSP advantage >15%)
- **S (Swerve):** Eliminate
- **E (Eliminate):** Hard eliminate

---

## ML Core Predictor

VÉLØ uses LightGBM gradient boosting to generate win and top-4 probabilities from 61 engineered features.

**See [ml_integration.md](references/ml_integration.md) for complete details:**
- 61-feature engineering pipeline (9 domains)
- LightGBM model training process
- Prediction pipeline integration
- Model retraining workflow

**Quick overview:**

```
Race Data → Feature Engineering (61 features)
         ↓
    LightGBM Models
         ├─→ p(win) probability
         └─→ p(top4) probability
         ↓
    RPD-C Tagging (ML + rules)
         ↓
    Combined Scoring
         ↓
    Quarantine Gates (Q5-Q9)
         ↓
    Final Verdict (STRIKE or QUARANTINE)
```

---

## Post-Race SIGMA

After results:
1. Load predictions from `predictions/` directory
2. Compare with actual results
3. Calculate containment (top-4 rate)
4. Identify systematic errors
5. Propose learning updates
6. Generate SIGMA report (PDF)

**SIGMA report format:**
- Executive summary with performance metrics
- Detailed race-by-race analysis
- Upset analysis (e.g., American State @ 17.0 SP)
- Learning proposals (e.g., P2 Reactivation tag)
- Doctrine implications

---

## Doctrine

**Truth before optimization:** 45% quarantine rate acceptable  
**Memory before learning:** Log predictions, run SIGMA, update logic  
**Doctrine before power:** Strict gates, no strikes where uncertain

---

## Files Reference

**Core workflow:**
- `scripts/process_race_meeting.py` — Batch processing automation

**Decision logic:**
- `references/quarantine_gates.md` — Q5-Q9 quarantine gates
- `references/rpd_tags.md` — RPD-C tagging system
- `references/confidence_tiers.md` — Confidence calculation
- `references/ml_integration.md` — ML core predictor

**Outputs:**
- `predictions/{meeting}_{date}_race{N}.json` — Race verdicts
- `results/STRIKE_RECOMMENDATIONS_{DATE}.pdf` — Strike report
- `results/SIGMA_{MEETING}_{DATE}_REPORT.pdf` — Post-race evaluation

---

## Example: 18 Feb 2026 (20 races, 3 meetings)

**Strike recommendations:** 11/20 (55%)  
**Quarantines:** 9/20 (45%)

**By meeting:**
- Punchestown (Heavy): 3/7 strikes (43%)
- Ludlow (Soft): 4/7 strikes (57%)
- Southwell (AW): 4/6 strikes (67%)

**Doctrine adherence:** Truth before optimization ✓

---

**For complete technical documentation, see `/home/ubuntu/velo-oracle-prime/docs/`**
