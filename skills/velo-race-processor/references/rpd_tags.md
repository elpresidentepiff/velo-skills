# RPD-C v2 Tag System Reference

## Overview

**RPD-C** (Runner Profile & Disposition - Calibrated v2) is a rule-based tagging system that classifies each runner based on evidence patterns.

**Purpose:** Filter out noise and focus on horses with genuine winning chances.

---

## The Tags

| Tag | Meaning | Action |
|:----|:--------|:-------|
| **T** | **Target** | Consider for strike |
| **H** | **Hold** | Monitor, backup pick |
| **P** | **Prep** | Exclude from consideration |
| **S** | **Swerve** | Eliminate |
| **E** | **Eliminate** | Hard eliminate |

---

## T (Target) — 4+ Positive Signals Required

**Positive signals:**
1. Peak form — RPR within 5 of career best
2. First-choice jockey — Trainer's #1 rider booked
3. Course winner — Won at this track before
4. Distance winner — Won at this distance before
5. Class match — OR matches class requirement
6. Optimal trip — Distance/going suit horse
7. Good draw — Draw bias score >0
8. Stable in form — Trainer has recent winners
9. Progressive — Improving form trend
10. Gear addition — First-time blinkers/visor

**Example:**
```python
positive_signals = [
    'peak_form',
    'first_choice_jockey',
    'c_d_winner',
    'good_draw',
    'stable_in_form',
]
# 5 signals → Tag = T (Target)
```

---

## H (Hold) — 3 Positive Signals

Solid contender, not standout. Monitor as backup pick.

---

## P (Prep) — 2+ Prep Indicators

**CRITICAL UPDATE (Post-American State SIGMA):**

P tag should be split into:
- **P1 (Prep)** — Not ready, avoid
- **P2 (Reactivation)** — Ready to fire after interventions

**Prep indicators:**
1. Long layoff (>90 days)
2. New yard (first run for new trainer)
3. Wind surgery (recent breathing operation)
4. Wrong trip (distance/going don't suit)
5. Jockey downgrade
6. Class rise (stepping up in class)
7. First-time headgear (testing new equipment)

**Reactivation signals (P → P2):**
- Wind surgery (problem **fixed**, not created)
- New yard (fresh start, not decline)
- Break <120 days (sufficient recovery)
- **BSP advantage >15%** (informed money recognizes value)

**Example:**
```python
if runner['prep_indicators'] >= 2:
    if runner['bsp_advantage'] > 15:
        tag = 'P2'  # Reactivation
    else:
        tag = 'P1'  # Prep
```

---

## S (Swerve) — 2+ Negative Signals

**Negative signals:**
1. Poor form (RPR declining)
2. Wrong going (suitability <40)
3. Unsuitable course (form score <30)
4. Wide draw penalty
5. Jockey downgrade
6. Class rise
7. Long layoff (>180 days)

---

## E (Eliminate) — 2+ Hard Elimination Signals

**Hard elimination signals:**
1. Outclassed (OR 20+ below class requirement)
2. Wrong distance (distance win rate = 0)
3. Never won (career win rate = 0 in non-maidens)
4. Extreme going mismatch (suitability <20)
5. Trainer/jockey combo fail (0% win rate together)
6. Extreme draw disadvantage (bias <-20)

---

## Tag Distribution (Typical 10-Horse Handicap)

- **T (Target):** 2-3 horses
- **H (Hold):** 2-3 horses
- **P (Prep):** 1-2 horses
- **S (Swerve):** 2-3 horses
- **E (Eliminate):** 1-2 horses

**VÉLØ only considers T and H tags for strike recommendations.**

---

## American State Learning (Critical)

**Race:** Wolverhampton 17 Feb 2026, Race 6

**What happened:**
- American State tagged **P (Prep)** due to: 70-day break, wind surgery, new yard
- BSP advantage: +19% (21.0 BSP → 17.0 SP)
- **Actual result:** Won @ 17.0

**What VÉLØ missed:**
- Wind surgery = breathing problem **FIXED**, not created
- New yard = fresh start, not decline
- 70-day break = sufficient recovery time
- **BSP advantage >15% = informed money recognized reactivation**

**Learning:**
- P tag misclassified the signal
- American State wasn't being prepped — he was **ready to fire**
- **Proposed R tag (Reactivation)** for horses with positive interventions + BSP advantage

**Updated logic:**
```python
if runner['rpd_tag'] == 'P' and runner['bsp_advantage'] > 15:
    runner['rpd_tag'] = 'P2'  # Reactivation
    runner['consider_for_strike'] = True
```
