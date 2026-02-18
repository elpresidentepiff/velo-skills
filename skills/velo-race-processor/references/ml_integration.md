# ML Integration — LightGBM Core Predictor

**Complete guide to VÉLØ's machine learning prediction pipeline.**

---

## Overview

The ML Core Predictor uses LightGBM gradient boosting to generate win and top-4 probabilities from 61 engineered features. These probabilities feed into the RPD-C tagging and quarantine gate systems.

---

## Architecture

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

## 61 Features (9 Domains)

### 1. Form Domain (10 features)
- `rpr_last_3_avg` — Average Racing Post Rating over last 3 runs
- `ts_last_3_avg` — Average Topspeed over last 3 runs
- `or_current` — Current Official Rating
- `form_consistency_score` — How consistent the horse's performances are
- `peak_form_recency` — How recently the horse ran its best race
- `form_decline_flag` — Is form declining?
- `class_drop_indicator` — Dropping in class (positive signal)
- `career_win_rate` — Win percentage across career
- `c_d_win_rate` — Win rate at this course/distance
- `recent_placings` — Top-3 finishes in last 5 runs

### 2. Pace Domain (8 features)
- `early_pace_score` — Early speed capability
- `late_pace_score` — Finishing speed capability
- `pace_geometry` — How this horse's pace profile fits the race shape
- `pace_collapse_probability` — Risk of running out of gas
- `closer_advantage` — Benefit from late pace (soft/heavy going)
- `front_runner_risk` — Risk of being caught late
- `pace_duel_exposure` — Risk of early pace battle
- `tactical_flexibility` — Ability to adapt pace tactics

### 3. Draw Domain (5 features)
- `draw_bias_score` — Historical advantage/disadvantage of this draw
- `draw_advantage_index` — Relative advantage vs field average
- `rail_position_flag` — Is this a rail draw?
- `wide_draw_penalty` — Penalty for wide draws
- `draw_going_interaction` — How draw advantage changes with going

### 4. Trainer/Jockey Domain (12 features)
- `trainer_strike_rate` — Win percentage
- `jockey_strike_rate` — Win percentage
- `trainer_jockey_combo_rate` — Win rate when paired
- `trainer_form_last_14d` — Recent stable form
- `jockey_form_last_14d` — Recent jockey form
- `trainer_c_d_rate` — Trainer win rate at this course/distance
- `jockey_c_d_rate` — Jockey win rate at this course/distance
- `trainer_intent_score` — Detected "go day" signals (0-100)
- `stable_confidence_flag` — Is stable in form?
- `jockey_booking_significance` — Is this a notable jockey booking?
- `trainer_pattern_match` — Historical pattern recognition
- `jockey_horse_history` — Previous rides on this horse

### 5. Course/Going/Distance Domain (10 features)
- `course_suitability_score` — How well horse suits this track
- `going_suitability_score` — How well horse handles this going
- `distance_suitability_score` — Optimal distance range
- `trip_match_score` — How well trip suits running style
- `surface_preference` — AW vs turf preference
- `track_shape_fit` — Flat/undulating/sharp turns
- `going_change_impact` — Effect of going change from last run
- `distance_change_impact` — Effect of distance change
- `course_experience` — Previous runs at this track
- `going_experience` — Previous runs on this going

### 6. Class Domain (6 features)
- `class_rating` — Numerical class level
- `class_movement` — Up/down/same vs last run
- `competitive_index` — Relative strength vs field
- `or_vs_class_gap` — How OR compares to class par
- `class_ceiling` — Estimated maximum class level
- `class_comfort_zone` — Optimal class range

### 7. Recency Domain (4 features)
- `days_since_last_run` — Freshness/fitness indicator
- `runs_this_season` — Race fitness
- `layoff_flag` — >60 days since last run
- `optimal_gap_match` — Is this the horse's preferred gap?

### 8. Market Domain (6 features)
- `market_rank` — Position in betting market (1st, 2nd, 3rd fav)
- `sp_estimate` — Estimated starting price
- `bsp_drift_indicator` — BSP vs SP advantage (>15% = informed money)
- `market_confidence` — How confident is the market?
- `overbet_flag` — Is this horse overbacked?
- `value_indicator` — Is this horse undervalued?

### 9. Scenario Domain (10 features)
- `hat_trick_bid` — Won last 2 at same class/C&D
- `reactivation_pattern` — Wind surgery + new yard + break <120d
- `bounce_back_setup` — Good horse, bad run, back to optimal conditions
- `track_specialist` — 3+ wins at this course
- `going_specialist` — 3+ wins on this going
- `distance_specialist` — 3+ wins at this distance
- `first_time_equipment` — Blinkers/visor/tongue tie first time
- `wind_surgery_flag` — Recent wind surgery
- `gelding_flag` — Recently gelded
- `trainer_angle` — Specific trainer pattern (e.g., "Elliott 2nd time out")

---

## LightGBM Model Training

### Hyperparameters

```python
params = {
    'objective': 'binary',
    'metric': 'binary_logloss',
    'boosting_type': 'gbdt',
    'num_leaves': 31,
    'learning_rate': 0.05,
    'feature_fraction': 0.9,
    'bagging_fraction': 0.8,
    'bagging_freq': 5,
    'verbose': -1,
    'early_stopping_rounds': 10,
    'num_boost_round': 100
}
```

### Training Process

1. **Load training data** — Historical race results with 61 features
2. **Split data** — 80% train, 20% validation
3. **Train WIN model** — Predict p(win)
4. **Train TOP4 model** — Predict p(top4)
5. **Evaluate** — AUC, LogLoss, calibration
6. **Save models** — Pickle to `models/velo_predictor_v1.pkl`

### Expected Performance

**WIN Model:**
- AUC: 0.92-0.95 (excellent discrimination)
- LogLoss: 0.12-0.15 (well-calibrated)

**TOP4 Model:**
- AUC: 0.70-0.75 (good discrimination)
- LogLoss: 0.55-0.65

---

## Prediction Pipeline

### 1. Feature Extraction

```python
from src.feature_engineering import FeatureEngineer

engineer = FeatureEngineer()
features = engineer.extract_features(runner_data)
# Returns: 61-element feature vector
```

### 2. ML Prediction

```python
from src.velo_pipeline import VeloPipeline

pipeline = VeloPipeline(model_path='models/velo_predictor_v1.pkl')
predictions = pipeline.predict(race_data)
# Returns: List of {runner, p_win, p_top4, rpd_tag, combined_score}
```

### 3. RPD-C Tagging (ML-Enhanced)

**Combines ML probabilities with rule-based signals:**

- **T (Target):** p(win) > 0.15 AND 4+ positive signals
- **H (Hold):** p(win) > 0.08 AND 3 positive signals
- **P (Prep):** p(win) < 0.05 OR prep indicators
- **S (Swerve):** p(win) < 0.03 OR negative signals
- **E (Eliminate):** p(win) < 0.01 OR hard eliminators

### 4. Combined Scoring

```python
combined_score = (0.6 * p_win) + (0.4 * p_top4)

# RPD multiplier
if rpd_tag == 'T':
    combined_score *= 1.2  # 20% boost
elif rpd_tag == 'P':
    combined_score *= 0.5  # 50% penalty
```

### 5. Quarantine Gates

See `quarantine_gates.md` for complete logic.

**Q8 (Market Chaos):**
- If top runner p(win) < 0.10 → QUARANTINE
- Reason: ML model has low confidence, market is chaotic

### 6. Confidence Adjustment

**ML probability thresholds:**

- **HIGH:** p(win) > 0.25 AND consensus
- **MEDIUM:** p(win) > 0.15 AND consensus
- **LOW:** p(win) > 0.08 OR conflicting picks
- **NONE:** Quarantined

---

## Model Retraining Workflow

### When to Retrain

- After 500+ new race results
- When AUC drops below 0.90 (WIN) or 0.68 (TOP4)
- After major rule changes (e.g., P2 tag implementation)

### Retraining Process

1. **Collect new data** — Export from predictions/ directory
2. **Merge with training set** — Append to `training_data/dataset.json`
3. **Retrain models** — Run `python src/train_model.py`
4. **Validate performance** — Check AUC, LogLoss on holdout set
5. **Deploy new model** — Replace `models/velo_predictor_v1.pkl`
6. **Run SIGMA** — Compare old vs new model on recent races

---

## Files Reference

**Core modules:**
- `src/feature_engineering.py` — 61-feature extraction
- `src/training_data.py` — Training dataset management
- `src/train_model.py` — LightGBM training script
- `src/velo_pipeline.py` — Integrated prediction pipeline

**Models:**
- `models/velo_predictor_v1.pkl` — Trained LightGBM models (WIN + TOP4)

**Training data:**
- `training_data/dataset.json` — Historical race results with features

---

## Troubleshooting

### Low WIN Model AUC (<0.90)

**Causes:**
- Insufficient training data (<1000 races)
- Feature quality issues (missing RPR, TS, OR)
- Overfitting (train AUC >> val AUC)

**Solutions:**
- Collect more historical data
- Improve feature engineering
- Reduce `num_leaves` to 15-20

### Low TOP4 Model AUC (<0.68)

**Causes:**
- Top-4 is harder to predict than wins
- Insufficient training data
- Feature set doesn't capture place potential

**Solutions:**
- Add pace/trip features (closers benefit from chaos)
- Increase training data to 2000+ races
- Consider separate models for different race types

### Quarantine Rate Too High (>60%)

**Causes:**
- Q8 threshold too strict (p_win < 0.10)
- ML model too conservative

**Solutions:**
- Lower Q8 threshold to 0.08
- Retrain model with more positive examples
- Review feature importance (are key features missing?)

---

**For complete technical details, see `/home/ubuntu/velo-oracle-prime/docs/ML_INTEGRATION_GUIDE.md`**
