# Usage Guide — VÉLØ Race Processor

**Complete guide to processing race meetings with VÉLØ Oracle Prime.**

---

## Quick Start

### 1. Prepare Race Card PDFs

Obtain race card PDFs from your data provider. VÉLØ expects:

- **Postdata summary** (`F_0011_XX_{VENUE}.pdf`)
- **Topspeed ratings** (`F_0032_TS_{VENUE}.pdf`)
- **Official ratings** (`F_0015_OR_{VENUE}.pdf`)
- **Premium picks** (`F_0015_PM_{VENUE}.pdf`) (optional)

### 2. Prompt Your AI Agent

> "Use velo-race-processor to process Punchestown 18 Feb 2026"

### 3. Provide Race Data

The AI will extract data from PDFs and process each race through the VÉLØ engine.

---

## Detailed Workflow

### Step 1: Extract Race Data

**From Postdata Summary PDF (`F_0011_XX`):**

```
Race 1 (14:00) - 2m Novices' Hurdle
Going: SOFT
Runners: 3
Postdata Pick: Island Bridge
Topspeed Pick: Island Bridge
Chaos Rating: 2/5
```

### Step 2: Run VÉLØ Engine

**Quarantine Gates Check:**
- Q5 (Heavy/Soft + 12+ runners): PASS (only 3 runners)
- Q6 (Small field <5): CONDITIONAL (3 runners)
- Q7 (Maiden no form): PASS (form available)
- Q8 (Market chaos): PASS (consensus pick)
- Q9 (Conflicting picks): PASS (consensus)

**Verdict:** STRIKE, HIGH confidence

**Rationale:**
- Small field (3 runners)
- Consensus (Postdata + Topspeed agree)
- Low chaos (2/5)
- Soft going (moderate predictability)

### Step 3: Generate Prediction

**Output:** `predictions/ludlow_20260218_race1.json`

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
  "topspeed_pick": "Island Bridge",
  "danger_horses": [],
  "rationale": "Small field (3 runners) + consensus + low chaos (2/5)"
}
```

### Step 4: Create Strike Recommendations Report

**Output:** `results/STRIKE_RECOMMENDATIONS_20260218.pdf`

**Contents:**
- Executive Summary
- Priority Strikes (HIGH confidence)
- Secondary Strikes (MEDIUM)
- Tertiary Strikes (LOW)
- Quarantined Races
- Key Insights

---

## Example Scenarios

### Scenario 1: AW Consensus (HIGH Confidence)

**Race:** Southwell Race 1 (14:20) - 1m Novice Stakes  
**Going:** AW Standard  
**Runners:** 3  
**Postdata:** Bank On Frank  
**Topspeed:** Bank On Frank  
**Chaos:** 2/5

**VÉLØ Verdict:** STRIKE, HIGH

**Why HIGH:**
- AW Standard (+1 tier)
- Small field (<5 runners)
- Consensus (Postdata + Topspeed agree)
- Low chaos (≤2)

**Expected win rate:** 70%+

---

### Scenario 2: Soft Going Consensus (MEDIUM Confidence)

**Race:** Ludlow Race 2 (14:33) - 2m3f Novices' Hurdle  
**Going:** SOFT  
**Runners:** 9  
**Postdata:** Misterdoc  
**Topspeed:** Misterdoc  
**Chaos:** 3/5

**VÉLØ Verdict:** STRIKE, MEDIUM

**Why MEDIUM:**
- Soft going (no tier adjustment)
- Moderate field (9 runners)
- Consensus (Postdata + Topspeed agree)
- Moderate chaos (3/5)

**Expected win rate:** 50%+

---

### Scenario 3: Heavy Going Conflicting Picks (LOW Confidence)

**Race:** Punchestown Race 3 (14:45) - 2m Mares Maiden Hurdle  
**Going:** HEAVY  
**Runners:** 10  
**Postdata:** Horse A  
**Topspeed:** Horse B  
**Chaos:** 4/5

**VÉLØ Verdict:** QUARANTINE (Q9)

**Why QUARANTINE:**
- Heavy going (S7 suppression)
- Conflicting picks (no consensus)
- High chaos (4/5)
- Q9 gate: Conflicting picks + chaos ≥4 → QUARANTINE

**Expected win rate:** Unknown (too uncertain)

---

### Scenario 4: Large Field Handicap (QUARANTINE)

**Race:** Southwell Race 3 (15:25) - 1m Handicap  
**Going:** AW Standard  
**Runners:** 12  
**Postdata:** Horse A  
**Topspeed:** Horse A  
**Chaos:** 5/5

**VÉLØ Verdict:** QUARANTINE (Q5)

**Why QUARANTINE:**
- Large field (12 runners)
- Chaos 5/5 (maximum uncertainty)
- Q5 gate: 12+ runners + chaos ≥4 → QUARANTINE
- Even with AW advantage, uncertainty too high

**Expected win rate:** Unknown (too uncertain)

---

## Batch Processing

### Using Process Script

**Automate multiple races:**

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
    {
        "number": 2,
        "time": "14:33",
        "title": "Novices' Hurdle",
        "distance": "2m3f",
        "going": "SOFT",
        "postdata": "Misterdoc",
        "topspeed": "Misterdoc",
        "runners": 9,
        "chaos_rating": 3,
    },
]

result = process_meeting(
    meeting_name="Ludlow",
    date="2026-02-18",
    pdf_dir="/home/ubuntu/upload",
    output_dir="/home/ubuntu/velo-oracle-prime/predictions",
    races=races
)

print(f"Processed {len(result['strikes'])} strikes, {len(result['quarantines'])} quarantines")
```

---

## Post-Race SIGMA Evaluation

### After Results Available

**Prompt your AI agent:**

> "Run SIGMA evaluation for Ludlow 18 Feb 2026"

**SIGMA Process:**
1. Load predictions from `predictions/` directory
2. Compare with actual results
3. Calculate containment (top-4 rate)
4. Identify systematic errors
5. Propose learning updates
6. Generate SIGMA report (PDF)

**Example SIGMA Output:**

```
SIGMA EVALUATION — LUDLOW 18 FEB 2026

STRIKE RECOMMENDATIONS: 4/7 (57%)
QUARANTINES: 3/7 (43%)

RESULTS:
- Race 1: Island Bridge WON @ 2/1 ✅ (HIGH confidence)
- Race 2: Misterdoc 2nd @ 13/8 ❌ (MEDIUM confidence)
- Race 4: The Newest One WON @ 5/2 ✅ (LOW confidence)
- Race 7: Fresh Kicks 3rd @ 11/4 ❌ (LOW confidence)

CONTAINMENT: 75% (3/4 horses in top-4)

LEARNING PROPOSALS:
- Soft going strike rate: 50% (2/4 wins)
- LOW confidence performed better than expected (50% vs 30% expected)
- Consider raising LOW confidence threshold
```

---

## Understanding Confidence Tiers

### HIGH Confidence (60%+ expected win rate)

**Characteristics:**
- Small field (<5 runners) + consensus
- AW Standard + consensus + chaos ≤2
- ML p(win) > 0.25 + consensus

**Staking:** 2-3 units  
**Portfolio:** Core selections

### MEDIUM Confidence (40-60% expected win rate)

**Characteristics:**
- Consensus + chaos ≤3
- AW Standard + chaos ≤3
- ML p(win) 0.15-0.25 + consensus

**Staking:** 1-2 units  
**Portfolio:** Secondary selections

### LOW Confidence (20-40% expected win rate)

**Characteristics:**
- Conflicting picks
- Chaos 4
- ML p(win) 0.08-0.15

**Staking:** 0.5-1 units  
**Portfolio:** Speculative selections

### NONE (Quarantined)

**Characteristics:**
- Heavy/soft going + 12+ runners
- Market chaos (ML p_win < 0.10)
- Conflicting picks + chaos ≥4

**Staking:** 0 units  
**Portfolio:** Excluded

---

## Advanced Features

### ML Core Predictor

**See [references/ml_integration.md](skills/velo-race-processor/references/ml_integration.md) for:**
- 61-feature engineering pipeline
- LightGBM model training
- Prediction pipeline integration
- Model retraining workflow

### RPD-C Tagging

**See [references/rpd_tags.md](skills/velo-race-processor/references/rpd_tags.md) for:**
- T (Target): 4+ positive signals
- H (Hold): 3 positive signals
- P (Prep): Exclude (unless P2 Reactivation)
- S (Swerve): Eliminate
- E (Eliminate): Hard eliminate

### Quarantine Gates

**See [references/quarantine_gates.md](skills/velo-race-processor/references/quarantine_gates.md) for:**
- Q5: Heavy/soft going + 12+ runners
- Q6: <5 runners (small field risk)
- Q7: Maiden with no form
- Q8: Market chaos (ML p_win < 0.10)
- Q9: Conflicting picks + chaos ≥4

---

## Best Practices

### 1. Process All Races

**Don't cherry-pick.** Process all races in a meeting to maintain systematic approach.

### 2. Respect Quarantine Gates

**Don't override quarantines.** If VÉLØ quarantines a race, there's a reason. Trust the doctrine.

### 3. Run Post-Race SIGMA

**Always evaluate.** SIGMA is how VÉLØ learns and improves.

### 4. Track Confidence Calibration

**Monitor win rates by tier.** If HIGH confidence wins 80%, thresholds may be too strict.

### 5. Document Upsets

**Learn from mistakes.** American State @ 17.0 SP led to P2 Reactivation tag proposal.

---

## Common Pitfalls

### ❌ Ignoring Quarantines

**Problem:** "I bet on a quarantined race and lost"  
**Solution:** Quarantines exist for a reason. Respect the gates.

### ❌ Overconfidence in LOW Strikes

**Problem:** "I staked 3 units on a LOW confidence pick"  
**Solution:** LOW confidence = 20-40% win rate. Stake accordingly.

### ❌ Not Running SIGMA

**Problem:** "I don't know why my strikes failed"  
**Solution:** SIGMA identifies systematic errors. Run it after every meeting.

### ❌ Cherry-Picking Races

**Problem:** "I only processed races I liked"  
**Solution:** Process all races systematically. Discipline over intuition.

---

## Support

**Issues:** https://github.com/elpresidentepiff/velo-skills/issues  
**Discussions:** https://github.com/elpresidentepiff/velo-skills/discussions  
**Documentation:** https://github.com/elpresidentepiff/velo-oracle-prime/docs/

---

*Truth before optimization. Memory before learning. Doctrine before power.*
