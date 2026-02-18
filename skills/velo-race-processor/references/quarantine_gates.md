# VÉLØ Quarantine Gates Reference

## Overview

Quarantine gates are decision filters that **refuse to issue strike recommendations** when uncertainty is too high. This embodies the doctrine: **Truth before optimization**.

---

## The 5 Quarantine Gates

### Q5: Chaos Mode

**Trigger:** Heavy/soft going + large field (12+ runners)

**Reason:**
- Heavy/soft going makes form unreliable
- Large fields increase randomness
- Combination creates chaos conditions

**Example:**
```python
if going in ['HEAVY', 'SOFT'] and runners >= 12:
    return "Q5_ACTIVE"  # Quarantine
```

**Historical data:** Win favourite strike rate drops from 35% (good going) to 22% (heavy going, large field).

---

### Q6: Small Field

**Trigger:** <5 runners

**Reason:**
- Form becomes less reliable in small fields
- Pace dynamics unpredictable
- Odds often compressed

**Action:** Conditional strike with adjusted confidence, or full quarantine depending on other factors.

---

### Q7: No Form Data

**Trigger:** Maiden race with no prior form

**Reason:**
- No historical performance data
- Market often misprices maidens
- High uncertainty

**Action:** Quarantine unless strong consensus exists.

---

### Q8: Market Chaos

**Trigger:** Odds swinging wildly, no clear favourite

**Reason:**
- Market uncertainty indicates information vacuum
- No consensus = high risk

**Example:**
```python
if favourite_odds > 4.0 or odds_volatility > 20:
    return "Q8_ACTIVE"  # Quarantine
```

---

### Q9: Conflicting Signals

**Trigger:** Postdata vs Topspeed disagree + no consensus

**Reason:**
- Expert disagreement indicates uncertainty
- No clear pattern

**Action:** Issue low-confidence strike or quarantine depending on chaos rating.

---

## Decision Logic

```python
def check_quarantine(race_data):
    # Q5: Chaos Mode
    if race_data['going'] in ['HEAVY', 'SOFT'] and race_data['runners'] >= 12:
        return {'quarantine': True, 'gate': 'Q5', 'reason': 'Chaos Mode'}
    
    # Q6: Small Field
    if race_data['runners'] < 5:
        # Conditional - may still issue strike with adjusted confidence
        pass
    
    # Q7: No Form Data
    if race_data['race_type'] == 'MAIDEN' and race_data['runners_with_form'] == 0:
        return {'quarantine': True, 'gate': 'Q7', 'reason': 'No form data'}
    
    # Q8: Market Chaos
    if race_data['favourite_odds'] > 4.0 or race_data['odds_volatility'] > 20:
        return {'quarantine': True, 'gate': 'Q8', 'reason': 'Market chaos'}
    
    # Q9: Conflicting Signals
    if not race_data['consensus'] and race_data['postdata'] != race_data['topspeed']:
        # May quarantine or issue low-confidence strike
        pass
    
    return {'quarantine': False}
```

---

## Confidence Adjustment

When quarantine is NOT triggered, adjust confidence based on conditions:

| Condition | Confidence Adjustment |
|:----------|:---------------------|
| AW standard going | +1 tier (LOW → MEDIUM) |
| Consensus (Postdata + Topspeed agree) | +1 tier |
| Small field (<5 runners) | Base: HIGH, -1 if no consensus |
| Soft going | -1 tier (MEDIUM → LOW) |
| Heavy going | -1 tier |
| Chaos 4-5/5 | -1 tier or quarantine |
| Large field (12+ runners) | -1 tier or quarantine |

---

## Historical Quarantine Rates

**18 Feb 2026 (20 races):**
- **Total quarantines:** 9/20 (45%)
- **By going:**
  - Heavy (Punchestown): 57% quarantine
  - Soft (Ludlow): 43% quarantine
  - AW Standard (Southwell): 33% quarantine

**Key insight:** Going conditions are the primary quarantine driver.
