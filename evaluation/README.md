# Final hold-out evaluation — Sleep-EDF, Team T1

These are the saved outputs of the team's completed hold-out run. The selected pipeline is **`CNN1_F2_TRANSFORMER5_FINAL68_seed0`**: CNN64 + 16 F2 features, followed by a Transformer with the current epoch and up to four preceding consecutive epochs.

## Files

| File | Purpose |
| --- | --- |
| [`../predictions.csv`](../predictions.csv) | Original submission CSV: `record,epoch,label`, 54,340 rows, 20 recordings and 10 hold-out participants. Includes long Wake periods. |
| [`holdout_prediction.json`](holdout_prediction.json) | Original prediction-time audit: registered commits, checkpoint hashes, CSV hash, recording coverage, start/end times and confirmation that labels were not supplied to the predictor. |
| [`holdout_evaluation.json`](holdout_evaluation.json) | Original subsequent scoring of the saved CSV: global, stage and participant metrics, and integer confusion counts. |
| [`holdout_confusion.png`](holdout_confusion.png) | Unchanged copy of the team-supplied hold-out confusion figure, renamed for this folder. Rows are reference stages; columns are predictions; percentages are normalised within each reference stage. |
| [`capstone_viggy_v2_holdout.ipynb`](capstone_viggy_v2_holdout.ipynb) | Executed notebook with retained outputs, including Sections 6.6–6.8 for registration verification, prediction and scoring. |

The CSV, JSON files and executed notebook are copied without modifying their contents. The first 80 cell sources of the executed notebook are identical to those in the [original registered notebook](../final_model/capstone_viggy_v2_final.ipynb); only the three hold-out cells, Sections 6.6–6.8, were appended. The registered notebook and weights remain in `final_model/`.

## Protocol and chronology

| Event | Original evidence / time (UTC, 27 November 2026) |
| --- | --- |
| Model and code frozen | Commit [`c10975593f05ce70442e4ab773df5e93ba4ce673`](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/c10975593f05ce70442e4ab773df5e93ba4ce673) |
| Expected score registered | Commit [`7f97660c9b617026acd39655f0f9d4f49bc98de7`](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/7f97660c9b617026acd39655f0f9d4f49bc98de7), 13:07:28 |
| Hold-out prediction started | 18:08:51 |
| Hold-out prediction completed | 18:23:10 |
| Saved CSV scored | 18:34:13 |

The model was refitted on all 68 development participants before registration. Hold-out prediction used the registered weights, scaler and inference rules, with `labels=None`. All eligible epochs were predicted without label-dependent cropping. Scoring subsequently compared those saved predictions with the hold-out annotations; it did not rerun inference or refit the model.

The field `metrics_computed: false` in `holdout_prediction.json` describes the prediction phase. Metrics were calculated later and are stored in `holdout_evaluation.json`.

## Results

| Metric | Full-recording hold-out result |
| --- | ---: |
| Cohen's kappa | 0.7880 |
| Macro-F1 | 0.7897 |
| Accuracy | 0.8882 |
| Balanced accuracy | 0.8502 |
| N1 precision | 0.4132 |
| N1 recall | 0.8077 |
| N1 F1 | 0.5467 |

The mean participant kappa is 0.7873, with sample SD 0.0669 across 10 participants. This differs from the registered development estimate of mean fold kappa 0.7787 ± 0.0174 across five folds: the cohorts and aggregation units differ. These are the team's permitted self-evaluation results; instructor scoring is separate.

See [the consolidated experiment log](../RESULTS.md) for the complete model-selection evidence, rejected experiments, development window evaluation and seed checks.

## Review and integrity

Review the notebook's saved outputs and the audit files. Training and hold-out prediction switches are saved as `False`. Keep them disabled when inspecting the completed run; this folder does not require a new hold-out prediction. The [root README](../README.md) describes the development-only reload checks and the external data/cache dependencies.

The SHA-256 of the original submitted CSV is:

```text
3bca9c0334a037887ae94516f51810b9ff0e5d779251869a48bb210194c94925
```

CSV coverage and its checksum can be verified directly. Recomputing agreement against reference labels also requires the original annotations and epoch alignment; the JSON provides the saved aggregate confusion counts. Neither additional training nor a change to the frozen pipeline is part of this review.
