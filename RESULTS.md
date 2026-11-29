# Results log — Sleep-EDF, Team T1

**Team:** Vicente Soares, Helena Fortuny, Dalya Yousif  
**Track:** `sleep_edf` — five-stage classification of 30-second epochs  
**Split unit:** participant; both nights stay together  
**Evaluation mode:** new participant  
**Primary metric:** Cohen's kappa  
**Consolidated:** 2026-11-29; final hold-out evaluated on 2026-11-27  
**Final model:** `CNN1_F2_TRANSFORMER5_FINAL68_seed0` — fixed seed 0  
**Repository:** https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1

This is the consolidated team log for the repository root. It brings together the three personal logs, their negative results and the completed final evaluation. It does not replace or backdate the personal histories. Original run dates are retained when supplied; missing dates, spreads or provenance are explicitly identified. Editing this document performs no model fitting or inference and does not alter checkpoints or `predictions.csv`.

**Final status:** the team selected CNN64 + F2 → Transformer5 using development results, refitted it on all 68 development participants, froze and committed its code/weights, committed `EXPECTED_SCORE.md`, and then generated one hold-out prediction set. The optional self-score was calculated from that saved CSV. The final model, preprocessing, seed and predictions were not changed after viewing hold-out results.

## 1. Final numbers and registration

| Result | Value | Scope / aggregation |
|---|---|---|
| Registered expected score | **0.7787 ± 0.0174** | Mean ± sample SD of kappa across five fixed participant folds A–E; full development recordings |
| Development kappa | 0.7787 | Pooled out-of-fold predictions; 68 participants, 133 recordings, 360,621 epochs |
| Development macro-F1 / accuracy / balanced accuracy | 0.7542 / 0.8864 / 0.8113 | Pooled out-of-fold predictions, full recordings |
| Supplied baseline under the same 68-subject harness | Kappa 0.728 ± 0.012; macro-F1 0.651 | Mean ± sample SD across A–E for kappa; pooled macro-F1 |
| Final hold-out kappa | **0.7880** | Pooled; one frozen model; 10 participants, 20 recordings, 54,340 eligible epochs |
| Final hold-out macro-F1 / accuracy / balanced accuracy | **0.7897 / 0.8882 / 0.8502** | Pooled predictions; all eligible Wake epochs retained |
| Hold-out participant kappa | 0.7873 ± 0.0669; range 0.6814–0.8849 | Unweighted participant mean ± sample SD; n=10; both nights pooled per person |
| Supplementary sleep-window CV, fusion | Mean fold kappa 0.6921 ± 0.0384; pooled kappa 0.6951 | Expert-defined sleep interval ±30 min; 168,696 existing out-of-fold predictions |

Pooled kappa, mean fold kappa and mean participant kappa are different summaries. Fold/participant SDs are descriptive spreads, not confidence intervals. A higher hold-out point estimate than development does not establish a statistically significant improvement. Published small-cohort/sleep-window scores and human-rater agreement are contextual references, not directly interchangeable performance targets.

- Final code/weights: [c10975593f05ce70442e4ab773df5e93ba4ce673](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/c10975593f05ce70442e4ab773df5e93ba4ce673).
- Expected-score registration: [7f97660c9b617026acd39655f0f9d4f49bc98de7](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/7f97660c9b617026acd39655f0f9d4f49bc98de7), a direct child of the model commit; [original `EXPECTED_SCORE.md`](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/7f97660c9b617026acd39655f0f9d4f49bc98de7/EXPECTED_SCORE.md).
- Frozen entry point: [final_model/capstone_viggy_v2_final.ipynb](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/c10975593f05ce70442e4ab773df5e93ba4ce673/final_model/capstone_viggy_v2_final.ipynb).
- Course scaffold revision: [`5949b723bbd34d172f072446dfcb802ef54b49f7`](https://github.com/farhad-abtahi/CM2013/tree/5949b723bbd34d172f072446dfcb802ef54b49f7); this is **not** the final team model commit.

The original registration remains the evidence that the expected score and model were fixed before prediction. A later documentation or integration commit must not be substituted for it.

## 2. Source map, dates and comparison inventory

| Evidence | Pinned source | What it establishes |
|---|---|---|
| V — Vicente | [Personal RESULTS.md](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/7f97660c9b617026acd39655f0f9d4f49bc98de7/RESULTS.md) | 25 historical iterations: one 3-subject baseline, five 8-subject configurations and 19 main 68-subject configurations; earlier diagnostics and rejected proposals |
| H — Helena | [Personal RESULTS.md](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/297461d95d1839d6cc83cc6ade83ca4e1b3c2fc7/RESULTS.md) | 15 configuration entries, including the C2/C1 naming alias, C11b and the later C14/C15 results |
| H — code | [track_sleep_edf.ipynb](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/297461d95d1839d6cc83cc6ade83ca4e1b3c2fc7/track_sleep_edf.ipynb) | Retained notebook; current execution uses cached development inputs and the C15 configuration |
| D — Dalya | [experiments/dalya/RESULTS.md](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/2f2bccad5bb0808d24d09dc231cee78fe66a34dc/experiments/dalya/RESULTS.md) | Shared TC1+C1 reference, four targeted modifications, earlier small-subset wavelet comparison |
| D — instructions | [experiments/dalya/README.md](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/2f2bccad5bb0808d24d09dc231cee78fe66a34dc/experiments/dalya/README.md) | Cached-artifact dependencies and the distinction between metric reconstruction and a fresh training run |
| D — comparison CSV | [N1_experiment_comparison.csv](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/2f2bccad5bb0808d24d09dc231cee78fe66a34dc/experiments/dalya/results/N1_experiment_comparison.csv) | Pooled baseline and targeted N1 metrics |
| Final run | `cnn_final.json`, `fusion_final.json`, `holdout_prediction.json`, `holdout_evaluation.json`, original CSV and executed notebook supplied by Vicente | Final training, registration, one frozen prediction set and full-precision self-scored hold-out metrics |
| Additional team methods | Supplied progress workbook, Helena Experiments / Dalya_Experiments sheets | Clarification of C11 relative powers, C14 robust scaling, C15 emissions/transitions and earlier wavelet/signal-screening rows |

**Configuration count:** the main reported A–E inventory contains **38 configuration rows: 19 in Vicente's series, 15 in Helena's, and four targeted modifications in Dalya's**. Dalya's TC1+C1 reference reuses the corresponding existing baseline and is not counted again. These are reported configurations, not 38 statistically independent studies or a claim that no two branches overlap conceptually. The separately reported 68-subject wavelet run and legacy EXP entries have incomplete protocol evidence and are listed outside this main count. The earlier 3-/8-subject work and signal-only screens are also separate.

The robustness study adds **20 head fits** (2 heads × 2 additional seeds × 5 folds), not 20 new architectural strategies. Final refitting adds two all-development training stages, not another CV comparison. The CNN64+2 EOG/EMG ablation, TC1-based neural fusion and other unexecuted proposals are not counted as completed experiments.

**Selection limitation:** configurations were compared repeatedly on the same development folds. A prospective fixed budget or nested CV was not maintained throughout; neither is invented retrospectively. Individual hypotheses/controls are retained where the original log documented them. The final hold-out was kept separate from model choice.

**Dates and commits:** run dates below come from the personal logs. A source commit identifies retained code or recorded evidence, not necessarily the date a run happened. Several configurations share a retained source revision. The consolidation was prepared on 2026-11-29; it is not presented as an earlier contemporaneous log. Dalya's source commit is dated 2026-11-14, but her individual run dates were not supplied. Helena's source commit is dated 2026-11-19. Neither missing run dates nor missing peer reviews have been invented.

### Selected existing Git history

| Commit date (UTC) | Existing commit | Recorded checkpoint |
|---|---|---|
| 2026-10-22 | [5d8d6f6](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/5d8d6f60c9be8e368b478851a09f523c6fba8af4) | First personal real-data results log |
| 2026-10-27 | [eb91e70](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/eb91e705c0e4da75deeb52df445274c46556ffc6) | Three-/eight-subject baseline and feature results |
| 2026-10-27 | [ba4d044](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/ba4d0444568781974bc13e6affa4f06b0e40ad7f) | F2, training-only crop and P1 checkpoint |
| 2026-10-29 | [c492f0f](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/c492f0f8e81230529c680b93647dd3f66a3a29b0) | 68-subject baseline/F2 and earlier exploratory models |
| 2026-10-31 | [171c204](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/171c204925f96db8819feda3585895d91cb5f827) | LP40 checkpoint |
| 2026-11-04 | [77e72bd](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/77e72bd30c7b3d671cdf16722405e832a0851b18) | Updated results and reorganised notebook workflow |
| 2026-11-11 | [59e7c99](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/59e7c995a8e66f16c232ed3a1bf62df8a3e1e078) | Earlier training-closure checkpoint, later revisited |
| 2026-11-15 | [da30d75](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/da30d753b9b2623636e0dad2f2b405e5175ee1d3) | Later personal results checkpoint |
| 2026-11-24 | [676daaa](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/676daaabed3b6e8b1b0c6e4f8725903e39aa434d) | Latest published personal development log before final freeze |
| 2026-11-27 | [c109755](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/c10975593f05ce70442e4ab773df5e93ba4ce673) | Final model/code and matching checkpoint freeze |
| 2026-11-27 | [7f97660](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/7f97660c9b617026acd39655f0f9d4f49bc98de7) | Expected-score registration before prediction |

## 3. Shared development protocol and final pipeline

### Data and splitting

- Sleep-EDF Expanded v1.0.0, Sleep-Cassette recordings; expert-scored 30-second epochs.
- EEG Fpz–Cz and horizontal EOG at 100 Hz. The stored chin EMG is a 1-Hz envelope aligned by MNE to the common analysis grid; it is not raw 100-Hz EMG.
- Stages 3/4 map to N3. Movement/unknown and incomplete epochs follow the supplied loader's eligible-epoch rules.
- Main development data: **68 participants, 133 recordings, 360,621 eligible epochs**. Original onset times preserve gaps. Full development test recordings retain Wake.
- Every A–E test epoch has one out-of-fold prediction; no participant's other night can enter training. All learned scaling, selection and models are fitted on training subjects only.
- A 30-minute training crop, where tested, uses training annotations only and never crops the main test predictions. Context is constructed on the original timeline before selecting training rows.

| Fold | Test participants | Test epochs |
|---|---|---:|
| A | SC400, SC405, SC411, SC417, SC422, SC428, SC434, SC441, SC446, SC452, SC458, SC463, SC471, SC477 | 73,831 |
| B | SC401, SC406, SC412, SC418, SC423, SC429, SC435, SC442, SC447, SC453, SC459, SC465, SC473, SC481 | 75,312 |
| C | SC402, SC407, SC413, SC419, SC425, SC430, SC436, SC443, SC449, SC454, SC460, SC466, SC474, SC482 | 70,216 |
| D | SC403, SC409, SC414, SC420, SC426, SC431, SC437, SC444, SC450, SC455, SC461, SC467, SC475 | 70,284 |
| E | SC404, SC410, SC415, SC421, SC427, SC433, SC438, SC445, SC451, SC457, SC462, SC470, SC476 | 70,978 |

Development stage supports are W 248,341; N1 17,877; N2 60,494; N3 11,610; REM 22,299. The ten reserved participants are SC408, SC416, SC424, SC432, SC440, SC448, SC456, SC464, SC472 and SC480. They were excluded from exploration, feature decisions and training.

### Metric and decision conventions

Kappa mean ± SD denotes the unweighted mean and **sample** SD across five folds unless another unit is explicitly stated. Accuracy, macro-F1, balanced accuracy and per-stage metrics normally pool the out-of-fold predictions. Historical rounded fold cells are not used to fabricate extra precision. Fold SD is not a significance threshold for a paired difference. No formal significance test is claimed.

The three branches developed in parallel. Each controlled variant is compared with its stated matched control; adoption refers to the current working reference in that branch, not the last rejected row. Final cross-team selection is separate. Keeping a model as an encoder or an experimental control does not mean adopting its standalone classifier for submission.

### Final model, fixed before hold-out

1. Use the unfiltered eligible Fpz–Cz epochs, each 3,000 samples at 100 Hz. Convert volts to µV, cast to float32, then divide by fixed 100 µV, preserving the training arithmetic. No LP40, label-based Wake crop or label-dependent prediction rule is added.
2. CNN1 has convolutional channels 16/32/64 and kernels 25/9/7; stride 2 in the first convolution, max pooling by 4 after the first two blocks and global average pooling at the end. It learns 64 coordinates per epoch.
3. F2 has 16 engineered values: five absolute EEG band powers, three Hjorth descriptors, EEG spectral entropy, EOG movement, EMG-envelope RMS and five relative EEG powers. Welch uses 256-sample Hann windows with 128-sample overlap. Bands are 0.5–4, 4–8, 8–11, 11–16 and 16–30 Hz. Relative powers divide by their sum, with zero handled explicitly.
4. Freeze the CNN; standardise F2 using training data only, concatenate CNN64 + F2 into 80 values and train a linear 80→64 projection plus Transformer5.
5. The Transformer has one encoder layer, four attention heads, dimension 64, feed-forward dimension 128, zero dropout and learned positions relative to the current epoch. It sees the current epoch plus at most four **consecutive preceding** epochs. Padding is masked, context resets at recording boundaries or onset gaps, and the current token supplies the five-class decision.
6. Class order is **W, N1, N2, N3, REM**. Both training stages use seed 0, 12 passes, batch 256, AdamW learning rate 0.001, weight decay 0.0001 and cross-entropy weights `n_train / (5 * count_train_class)`.

Feature selection in the final pipeline is an explicit pass-through retaining 64 learned coordinates and 16 F2 values. TC1's 33 columns already append a past F2 block and availability flag; using current F2 at each Transformer step lets the head handle the five-epoch temporal window without explicitly duplicating that block. A 64+33 fusion was not tested and is not claimed to be worse.

## 4. Earlier real-data exploration — separate cohorts

| Iteration | Run date from source | Configuration / cohort | Subject kappa mean ± SD | Pooled kappa | Pooled macro-F1 | Decision |
|---|---|---|---|---|---|---|
| V01 | 2026-10-22 | 3 subjects / 6 recordings / 16,688 epochs; supplied baseline | 0.720 ± 0.119 | 0.729 | 0.622 | Initial plumbing/data reference; not compared directly with larger cohorts |
| V02 | 2026-10-22 | 8 subjects / 16 recordings / 44,303 epochs; B0 | 0.824 ± 0.068 | 0.825 | 0.751 | Fixed eight-subject baseline |
| V03 | 2026-10-22 | Same eight subjects; replace absolute band powers with relative powers (F1) | 0.828 ± 0.054 | 0.829 | 0.758 | Provisional reference, later replaced by F2 |
| V04 | 2026-10-22 | Same eight subjects; original + relative powers (F2, 16 features) | 0.837 ± 0.052 | 0.837 | 0.762 | Adopted for this exploration; then re-evaluated on 68 subjects |
| V05 | 2026-10-27 | Same eight subjects; training-only Wake crop with F2 | 0.813 ± 0.051 | 0.813 | 0.758 | Not kept: lower primary metric; N1 recall/precision trade-off recorded |
| V06 | 2026-10-27 | Same eight subjects; EEG-only LP35 with F2 (P1) | 0.833 ± 0.054 | 0.833 | 0.757 | Not kept: lower primary metric, 7/8 subjects worse than F2 |

Evidence: V's original iteration entries and [archived exploratory notebook](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/c10975593f05ce70442e4ab773df5e93ba4ce673/capstone_viggy.ipynb); selected real commits are listed above. The shared initial baseline copied into colleagues' logs is recorded once here.

Both nights remain grouped in 3-/8-fold LOSO. In these pilots a fold contains one person, so fold and subject units coincide. The 8-subject cohort overlaps the later 68-subject cohort and is not an independent validation set. The early crop used retained-row margins; the later main implementation uses original elapsed times. A larger-cohort score drop is not evidence that a feature change harmed the same population. The proposed eight-subject M1 classifier comparison was not executed; it is not relabelled as the later 68-subject LR1 run.

## 5. Vicente — 19 main configurations, fixed A–E

| Experiment ID | Features / context | Fold kappa mean ± SD | Pooled kappa | Accuracy | Macro-F1 | Balanced accuracy | N1 recall | N1 F1 | Fit min | Final role |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| B0_68_fixed_AE | 11 | 0.728 ± 0.012 | 0.728 | 0.873 | 0.651 | 0.628 | 0.131 | 0.191 | 35.2 | Cohort-matched supplied baseline |
| F2_68_fixed_AE | 16 | 0.735 ± 0.017 | 0.735 | 0.876 | 0.659 | 0.638 | 0.135 | 0.195 | 46.3 | Adopted as single-epoch engineered reference |
| LP40_68_fixed_AE | 16 | 0.736 ± 0.018 | 0.736 | 0.876 | 0.661 | 0.641 | 0.129 | 0.187 | 44.6 | Not kept: small mixed gains; N1 F1 lower |
| C1_68_crop30_fixed_AE | 16 | 0.729 ± 0.024 | 0.729 | 0.868 | 0.666 | 0.653 | 0.195 | 0.241 | 20.0 | Not kept as primary model; crop trade-off retained |
| LR1_68_fixed_AE | 16 | 0.592 ± 0.024 | 0.591 | 0.768 | 0.600 | 0.705 | 0.456 | 0.259 | 2.8 | Not kept: kappa lower in all five folds |
| TC1_68_fixed_AE | 33 | 0.751 ± 0.020 | 0.751 | 0.883 | 0.677 | 0.654 | 0.153 | 0.223 | 35.9 | Adopted as engineered temporal reference |
| TC1_C1_68_crop30_fixed_AE | 33 | 0.750 ± 0.026 | 0.750 | 0.879 | 0.688 | 0.672 | 0.226 | 0.282 | 14.5 | Not kept for primary kappa; N1/macro-F1 alternative and Dalya control |
| SEL40_68_fixed_AE | 16 | 0.736 ± 0.017 | 0.736 | 0.876 | 0.660 | 0.640 | 0.135 | 0.193 | 26.3 | Not kept: local benefit, negligible aggregate gain |
| TC1_LP40_68_fixed_AE | 33 | 0.751 ± 0.022 | 0.752 | 0.883 | 0.678 | 0.656 | 0.148 | 0.217 | 65.5 | Not kept: no clear kappa gain over TC1 |
| TC1_SIGMA_68_fixed_AE | 34 | 0.755 ± 0.018 | 0.756 | 0.885 | 0.681 | 0.658 | 0.157 | 0.230 | 57.3 | Highest observed RF in this series; not selected for submission |
| TC1_AR16_68_fixed_AE | 33 | 0.753 ± 0.023 | 0.7532 | 0.8838 | 0.6800 | 0.6565 | 0.1621 | 0.2330 | 66.2 | Not kept: small mixed gain over TC1, below sigma |
| CNN1_68_fixed_AE | 64 learned / 1 epoch | 0.703 ± 0.035 | 0.703 | 0.841 | 0.687 | 0.768 | 0.627 | 0.366 | 12.2 | Retained as fold-specific encoder / learned control; not final standalone classifier |
| CNN1_LSTM1_68_fixed_AE | 64 learned / 1 epoch | 0.7294 ± 0.0299 | 0.729 | 0.858 | 0.706 | 0.773 | 0.6194 | 0.3872 | 2.8 (head) | Retained as no-past-context head control |
| CNN1_LSTM5_68_fixed_AE | 64 learned / up to 5 epochs | 0.7664 ± 0.0335 | 0.765 | 0.879 | 0.739 | 0.804 | 0.6738 | 0.4548 | 2.9 (head) | Retained as matched recurrent context comparator |
| CNN1_TRANSFORMER5_68_fixed_AE | 64 learned / up to 5 epochs | 0.7741 ± 0.0178 | 0.7739 | 0.8835 | 0.7484 | 0.8064 | 0.6658 | 0.4527 | 4.8 (head) | Matched comparator; superseded by fusion |
| CBRAMOD_LR_68_fixed_AE | 200 learned / 1 epoch | 0.6376 ± 0.0246 | 0.637 | 0.803 | 0.622 | 0.702 | 0.4618 | 0.2882 | 50.6 (LR) | Not kept: all five fold kappas below CNN1 |
| CBRAMOD_MLP64_68_fixed_AE | 200 learned / 1 epoch | 0.6366 ± 0.0315 | 0.636 | 0.803 | 0.626 | 0.698 | 0.4962 | 0.2991 | 1.0 (MLP) | Not kept: no primary-metric improvement over CBraMod+LR |
| CNN1_F2_TRANSFORMER5_68_fixed_AE | 64 CNN + 16 F2 / epoch; up to 5 epochs | 0.7787 ± 0.0174 | 0.7787 | 0.8864 | 0.7542 | 0.8113 | 0.695 | 0.464 | 5.2 (projection + head) | Selected; original seed 0; final refit is a separate artifact |
| CNN2D_68_fixed_AE | 1 × 101 × 57 log-PSD; 64 learned / 1 epoch | 0.692 ± 0.034 | 0.691 | 0.837 | 0.677 | 0.747 | 0.585 | 0.354 | 46.6 (STFT + CNN2D) | Not kept: lower kappa than CNN1D in 4/5 folds |

All rows report 68 subjects, 133 recordings and 360,621 common test epochs. Only the two crop variants reduce training epochs. Default RF is StandardScaler + 200 trees, class_weight balanced, seed 0, fitted inside each fold. Selection retains all stated features.

The Transformer5/fusion rows use the later saved-prediction recomputation supplied in the participant/window diagnostic. The older personal log printed Transformer5 as 0.7742 ± 0.0180 and fusion at three decimals. The revised precision is not derived by averaging the printed three-decimal fold cells and is not a new fit. Other rows retain their supplied precision.

Times sum five fold fits from separate Colab runs. LSTM/Transformer/fusion times cover the **head** (and fusion projection), excluding the reused 12.2-minute CNN fit and feature preparation. CBraMod classifier times exclude the shared 3.9-minute embedding extraction; its LR used CPU and MLP GPU. CNN2D's 46.6 minutes include batch STFT and the full network. These are not a controlled end-to-end speed benchmark.

### Dated iteration and adoption record

| Iteration | Date retained from personal log | Configuration | Matched control / branch reference | Better? | Adoption decision | Code evidence at frozen revision |
|---|---|---|---|---|---|---|
| V07 | 2026-10-29 | `B0_68_fixed_AE` | — | Reference | Established original baseline | V code, 1.4–1.5 / B0 |
| V08 | 2026-10-29 | `F2_68_fixed_AE` | B0_68 | Yes, descriptively; 5/5 folds | Kept as the 16-feature reference; gain is small, not a significance claim | V code, 1.4–1.5 / F2 |
| V09 | 2026-10-29; closure confirmed 2026-10-31 | `LP40_68_fixed_AE` | F2_68 | No clear improvement | Not kept: 3/5 folds improve; N1 F1 falls; retain F2 | V code, LP40 run flag |
| V10 | 2026-10-31 | `C1_68_crop30_fixed_AE` | F2_68 | No | Not kept as primary: lower kappa despite N1/macro-F1 improvement | V code, C1 training crop |
| V11 | 2026-10-31 | `LR1_68_fixed_AE` | F2_68 | No | Not kept: lower kappa in 5/5 folds; retain RF | V code, LR1 run flag |
| V12 | 2026-11-02 | `TC1_68_fixed_AE` | F2_68 | Yes; 5/5 folds | Kept as engineered temporal reference; 62/68 participants improve | V code, TC1 run flag |
| V13 | 2026-11-02 | `TC1_C1_68_crop30_fixed_AE` | TC1_68 | No primary-kappa gain | Not kept as main model; preserve N1/macro-F1 branch and crop control | V code, TC1+C1 run flag |
| V14 | 2026-11-02; diagnosis consolidated 2026-11-04 | `SEL40_68_fixed_AE` | F2_68 (matched filter control) | No clear aggregate gain | Not kept: selected-epoch benefit does not establish a full-cohort improvement | V code, SEL40 run flag |
| V15 | 2026-11-10 | `TC1_LP40_68_fixed_AE` | TC1_68 | No clear gain | Not kept: mean kappa unchanged at reported precision; N1 F1 falls | V code, TC1_LP40 run flag |
| V16 | Recorded 2026-11-14 | `TC1_SIGMA_68_fixed_AE` | TC1_68 | Small positive change in 5/5 folds | Kept as RF candidate/reference evidence; later not selected as final architecture | V code, 5.2–5.6 |
| V17 | Recorded 2026-11-14 | `TC1_AR16_68_fixed_AE` | TC1_68; compare adopted sigma too | No advantage over the higher-scoring RF candidate | Not kept: mixed folds; Welch retained for the engineered reference | V code, 5.7–5.10 |
| V18 | 2026-11-14 | `CNN1_68_fixed_AE` | F2 and RF references; learned branch begins | No over the engineered reference | Kept as a learned encoder/control, not the final single-epoch classifier | V code, 5.11–5.14 |
| V19 | 2026-11-14 | `CNN1_LSTM1_68_fixed_AE` | CNN1 | Yes versus CNN1; no new temporal context | Kept as the one-epoch LSTM control | V code, 5.15–5.16 |
| V20 | 2026-11-14 | `CNN1_LSTM5_68_fixed_AE` | LSTM1 | Yes versus LSTM1 in 5/5 folds | Kept as recurrent comparator; context gain measured with the same head | V code, 5.15–5.16 |
| V21 | 2026-11-14 | `CNN1_TRANSFORMER5_68_fixed_AE` | LSTM5 | Yes descriptively in 4/5 folds | Kept as candidate and matched fusion comparator; later superseded | V code, 5.17–5.18 |
| V22 | 2026-11-14 | `CBRAMOD_LR_68_fixed_AE` | CNN1 | No | Not kept: frozen encoder + linear head below CNN1 in 5/5 folds | V code, 5.19–5.21 |
| V23 | 2026-11-15 | `CBRAMOD_MLP64_68_fixed_AE` | CBraMod+LR | No primary improvement | Not kept: N1 F1 rises slightly, mean kappa does not | V code, 5.22–5.23 |
| V24 | 2026-11-19 | `CNN1_F2_TRANSFORMER5_68_fixed_AE` | Transformer5 | Small descriptive gain; 4/5 folds at seed 0 | Kept after paired participant/seed checks; selected before hold-out | V code, 5.24–5.25 |
| V25 | 2026-11-19 | `CNN2D_68_fixed_AE` | CNN1D | No in this tested configuration | Not kept: 4/5 fold kappas lower than CNN1D; no claim about all 2D approaches | V code, 5.26–5.27 |

All V code references above resolve to the [frozen final/development notebook](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/c10975593f05ce70442e4ab773df5e93ba4ce673/final_model/capstone_viggy_v2_final.ipynb); historical outputs and dates remain in [V's personal log](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/7f97660c9b617026acd39655f0f9d4f49bc98de7/RESULTS.md). The shared final revision contains multiple configurations; the cell/configuration identifies the corresponding experiment. The run date and commit date are not asserted to coincide.

### Printed kappa by fold, original seed 0

| Configuration | A | B | C | D | E |
|---|---:|---:|---:|---:|---:|
| B0 | 0.743 | 0.716 | 0.730 | 0.715 | 0.737 |
| F2 | 0.753 | 0.718 | 0.739 | 0.717 | 0.748 |
| LP40 | 0.756 | 0.719 | 0.736 | 0.716 | 0.751 |
| C1 | 0.749 | 0.689 | 0.734 | 0.731 | 0.744 |
| LR1 | 0.596 | 0.550 | 0.598 | 0.608 | 0.606 |
| TC1 | 0.774 | 0.732 | 0.749 | 0.731 | 0.770 |
| TC1+C1 | 0.778 | 0.711 | 0.747 | 0.747 | 0.768 |
| SEL40 | 0.752 | 0.718 | 0.737 | 0.720 | 0.752 |
| TC1+LP40 | 0.774 | 0.731 | 0.751 | 0.729 | 0.773 |
| TC1+sigma | 0.775 | 0.741 | 0.753 | 0.734 | 0.773 |
| TC1+AR16 | 0.776 | 0.733 | 0.751 | 0.729 | 0.776 |
| CNN1 | 0.648 | 0.698 | 0.743 | 0.720 | 0.707 |
| LSTM1 | 0.677 | 0.743 | 0.752 | 0.736 | 0.739 |
| LSTM5 | 0.708 | 0.772 | 0.785 | 0.791 | 0.776 |
| Transformer5 | 0.743 | 0.777 | 0.789 | 0.781 | 0.781 |
| CBraMod+LR | 0.622 | 0.602 | 0.654 | 0.651 | 0.659 |
| CBraMod+MLP64 | 0.592 | 0.615 | 0.661 | 0.662 | 0.653 |
| Fusion | 0.748 | 0.789 | 0.786 | 0.783 | 0.787 |
| CNN2D | 0.643 | 0.678 | 0.735 | 0.696 | 0.708 |

## 6. Helena — 15 reported A–E configurations

| ID | Run date from log | Features | Change | Fold kappa mean ± SD | Pooled kappa | Accuracy | Macro-F1 | Balanced accuracy |
|---|---|---|---|---:|---:|---:|---:|---:|
| C2 | 2026-11-12 | 11 | Training-only Wake crop, original features | 0.724 ± 0.022 | 0.724 | 0.866 | 0.657 | 0.643 |
| C3 | 2026-11-13 | 11 | C2 + 0.5–40 Hz band-pass | 0.724 ± 0.022 | 0.724 | 0.866 | 0.659 | 0.647 |
| C4 | 2026-11-13 | 11 | C2 + EEG LP40 | 0.725 ± 0.022 | 0.724 | 0.866 | 0.660 | 0.649 |
| C5 | 2026-11-13 | 11 | C4 with balanced_subsample RF weighting | 0.724 ± 0.022 | 0.724 | 0.866 | 0.660 | 0.649 |
| C6 | 2026-11-13 | 11 | C4 with no class weighting | 0.726 ± 0.019 | 0.725 | 0.866 | 0.665 | 0.658 |
| C7 | 2026-11-13 | 14 | C6 + SEF95, theta/alpha and delta/theta | 0.728 ± 0.024 | 0.727 | 0.867 | 0.665 | 0.658 |
| C8 | 2026-11-13 | 11 | Replace C6 absolute EEG powers with relative powers | 0.733 ± 0.024 | 0.733 | 0.870 | 0.670 | 0.664 |
| C9 | 2026-11-13 | 10 | C8 without Hjorth activity | 0.707 ± 0.030 | 0.706 | 0.857 | 0.627 | 0.619 |
| C10 | 2026-11-13 | 10 | C8 without spectral entropy | 0.729 ± 0.022 | 0.728 | 0.867 | 0.667 | 0.662 |
| C11 | 2026-11-17 | 11 | Selective LP40, relative powers, balanced RF | 0.735 ± 0.024 | 0.734 | 0.871 | 0.667 | 0.656 |
| C11b | 2026-11-17 | 11 | Selective LP40, relative powers, no class weighting | 0.735 ± 0.023 | 0.735 | 0.871 | 0.670 | 0.663 |
| C12 | 2026-11-17 | 23 | C11b + previous signal features and availability flag | 0.755 ± 0.026 | 0.754 | 0.881 | 0.692 | 0.682 |
| C13 | 2026-11-17 | 35 | C12 + next signal features and availability flag | 0.757 ± 0.026 | 0.757 | 0.882 | 0.694 | 0.684 |
| C14 | 2026-11-19 | 23 | C12 + within-recording median/IQR feature scaling | 0.745 ± 0.012 | 0.745 | 0.877 | 0.664 | 0.649 |
| C15 | 2026-11-19 | 23 | C12 RF + prior-adjusted emissions and whole-night HMM/Viterbi | 0.723 ± 0.016 | 0.723 | 0.857 | 0.689 | 0.743 |

These runs report 68 subjects, 133 recordings, fixed subject folds A–E and 30-minute **training-only** Wake cropping. The team confirmed shared folds; exact epoch arrays and gap handling were not independently audited for every historical export. Preserve this distinction from the verified final hold-out artifacts. Seed 0 is reported in the supplied configuration table; some earlier settings were originally marked for verification. No missing fit times are invented.

**Aliases:** the first crop-only run is headed `C1_68_crop30_fixed_AE` in Helena's log and is called C2 in the shared comparison table. It has 11 features and is different from Vicente's 16-feature C1. The canonical source export IDs below preserve the original names. C11/C11b filenames contain `absolute`; the later supplied methods correction states their five band columns sum to one and use **relative powers**. C11 changes both filtering and band representation against C4, so it is not a clean filter ablation.

**C14:** subtract each feature's median and divide by its IQR separately within each whole recording, then construct current/past blocks and a flag (23 fields). Whole-recording statistics make this offline. **C15:** divide RF posteriors by training-class priors; estimate transition probabilities from training nights with add-one smoothing; Viterbi-decode the whole test night. This changes prior adjustment and temporal decoding together and allows subsequent scores to influence earlier decisions. Its balanced-accuracy increase is not assigned to N1 without per-stage evidence.

### Controls and adoption decisions

| ID | Control / current branch reference | Better? | Kept / decision | Retained source configuration |
|---|---|---|---|---|
| C2 | Original 11-feature baseline; new branch reference | Reference / branch baseline | Kept as this branch baseline; later superseded | H source; `C1_68_crop30_fixed_AE` |
| C3 | C2 | No clear gain | Not kept: kappa unchanged; little aggregate change | H source; `C3_68_crop30_fixed_AE` |
| C4 | C2 | Small descriptive gain only | Kept as filter branch for controlled feature/weight tests, not final model | H source; `C4_68_crop30_LP40_fixed_AE` |
| C5 | C4 | No | Not kept: no primary benefit | H source; `C5_68_crop30_LP40_balanced_subsample_fixed_AE` |
| C6 | C4 | Small descriptive change | Kept as unweighted feature-test reference | H source; `C6_68_crop30_LP40_no_balance_fixed_AE` |
| C7 | C6 | Small change without macro-F1 improvement | Not kept: extra features added little; C6/C8 retained for subsequent comparisons | H source; `C7_68_crop30_LP40_14features_no_balance_fixed_AE` |
| C8 | C6 | Yes descriptively | Kept as the relative-power reference | H source; `C8_68_crop30_LP40_relativebands_no_balance_fixed_AE` |
| C9 | C8 | No | Not kept: marked kappa and N3-recall loss; restore activity | H source; `C9_68_crop30_LP40_relative_no_activity_no_balance_fixed_AE` |
| C10 | C8 | No | Not kept: no simplification benefit at preserved performance | H source; `C10_68_crop30_LP40_relative_no_entropy_no_balance_fixed_AE` |
| C11 | C4, with two changes; C8 is the stronger comparison reference | No clean filter attribution | Superseded by C11b; do not attribute all change to selective filtering | H source; `C11_68_crop30_selectiveLP40_absolute_balanced_fixed_AE` |
| C11b | C8 | Small descriptive gain | Kept as selective-filter reference; near-equivalent macro-F1 to C8 | H source; `C11b_68_crop30_selectiveLP40_absolute_no_balance_fixed_AE` |
| C12 | C11b | Yes in all five reported folds | Kept as past-context RF reference | H source; `C12_68_crop30_selectiveLP40_relative_prev1_no_balance_fixed_AE` |
| C13 | C12 | Small descriptive gain | Kept as an offline comparator; highest reported RF in this branch, not final team model | H source; `C13_68_crop30_selectiveLP40_relative_prev1next1_no_balance_fixed_AE` |
| C14 | C12 | No | Not kept: lower kappa despite smaller fold spread; return to C12 | H source; `C14_68_crop30_selectiveLP40_relative_recnorm_prev1_no_balance_fixed_AE` |
| C15 | C12 | No on primary kappa | Not kept: balanced recall rises but kappa/accuracy fall; return to C12 | H source; `C15_68_crop30_selectiveLP40_relative_prev1_hmm_no_balance_fixed_AE` |

### Printed kappa by fold

| ID | A | B | C | D | E |
|---|---:|---:|---:|---:|---:|
| C2 | 0.745 | 0.689 | 0.725 | 0.726 | 0.737 |
| C3 | 0.747 | 0.692 | 0.720 | 0.722 | 0.742 |
| C4 | 0.744 | 0.691 | 0.719 | 0.724 | 0.744 |
| C5 | 0.744 | 0.691 | 0.719 | 0.724 | 0.744 |
| C6 | 0.743 | 0.695 | 0.724 | 0.726 | 0.742 |
| C7 | 0.745 | 0.689 | 0.728 | 0.727 | 0.750 |
| C8 | 0.756 | 0.696 | 0.731 | 0.730 | 0.753 |
| C9 | 0.739 | 0.667 | 0.692 | 0.703 | 0.732 |
| C10 | 0.750 | 0.692 | 0.731 | 0.727 | 0.743 |
| C11 | 0.754 | 0.696 | 0.734 | 0.736 | 0.755 |
| C11b | 0.755 | 0.698 | 0.735 | 0.734 | 0.753 |
| C12 | 0.780 | 0.717 | 0.754 | 0.745 | 0.777 |
| C13 | 0.785 | 0.724 | 0.754 | 0.743 | 0.782 |
| C14 | 0.749 | 0.729 | 0.743 | 0.742 | 0.763 |
| C15 | 0.721 | 0.705 | 0.718 | 0.720 | 0.750 |

Historical H configurations and their recorded outputs are in [Helena RESULTS.md](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/297461d95d1839d6cc83cc6ade83ca4e1b3c2fc7/RESULTS.md). The retained notebook's C15 execution loads `saved_data/dataset_C11.joblib` and `saved_data/recording_ids_C11.joblib`, uses `add_previous_epoch` and `evaluate_hmm`, and exports metrics and matrices. This is a declared artifact dependency, not a claim that its current default cell reconstructs all 15 historical experiments from raw EDFs. C14/C15 method details above also use the supplied progress workbook. C13's future features, C14's recording-wide statistics and C15's whole-night decoding have different information availability from the final past-only fusion pipeline.

## 7. Dalya — four targeted N1 modifications

| Iteration | Experiment | Features | Fold kappa mean ± SD | Pooled kappa | Accuracy | Macro-F1 | N1 recall | N1 F1 | Balanced accuracy | Decision |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Reference | TC1+C1 Baseline | 33 | 0.750198 ± 0.025996 | 0.749713 | 0.878706 | 0.688077 | 0.225765 | 0.282346 | 0.672 (rounded source) | Shared V13 reference, not an extra configuration |
| D01 | 01_transition_N1_bridge | 33; post-processing | 0.750266 ± 0.025928 | 0.749783 | 0.878723 | 0.688705 | 0.229737 | 0.285189 | 0.672770 | Not kept: negligible kappa gain; 213 changes; uses next prediction |
| D02 | 02_relative_temporal_delta | 38 | 0.749594 ± 0.025869 | 0.749107 | 0.878454 | 0.687657 | 0.224926 | 0.282632 | 0.671909 | Not kept: no primary-metric or N1-recall gain |
| D03 | 04_n1_weight15 | 33 | 0.749608 ± 0.026687 | 0.749103 | 0.878468 | 0.686622 | 0.216871 | 0.276120 | 0.671203 | Not kept: kappa and N1 recall lower |
| D04 | TC1_C1_YASA_Spindles_68_AE | 37 | 0.749236 ± 0.025973 | 0.748767 | 0.878188 | 0.687821 | 0.227499 | 0.283415 | 0.672719 | Not kept: small N1-recall increase with lower kappa |

All four variants report 68 subjects, 133 recordings, 360,621 common test epochs and fixed participant folds A–E. Their retained source is [commit `2f2bcca`](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/2f2bccad5bb0808d24d09dc231cee78fe66a34dc); individual run dates are not recorded in that log and are not manufactured from its commit date. The shared control is a balanced 200-tree RF with 33 TC1+C1 features and training-only Wake crop.

- **D01:** replace an isolated predicted N2 between predicted N1 epochs; 213 predictions change. This uses a subsequent prediction and is an exploratory rule, not an AASM scoring rule. N1 pooled recall increases by 0.397 percentage points, a small descriptive change. Better than the retained reference in a meaningful sense: **no**; not kept.
- **D02:** append five current-minus-previous relative EEG powers (38 fields). Better than the retained reference: **no**; not kept.
- **D03:** increase N1 training sample weights by 1.5 on top of the balanced RF. Better than the retained reference: **no**; not kept.
- **D04:** append YASA spindle count, mean duration, mean amplitude and mean frequency (37 fields). The reported fitting time is about 26.28 minutes and seed 0 is supplied for this run; the three other variant seeds were not independently verified. Better than the retained reference: **no**; not kept. No new YASA/threshold variant is selected after hold-out.

The per-fold N1-recall mean ± SD is 0.226681 ± 0.048401 for the reference, 0.230687 ± 0.050190 for D01, 0.225836 ± 0.045295 for D02, 0.217523 ± 0.050368 for D03 and 0.228642 ± 0.047893 for D04.

**Evidence and reproducibility:** the [N1 notebook](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/2f2bccad5bb0808d24d09dc231cee78fe66a34dc/experiments/dalya/notebooks/Dalya_N1_Experiments_Clean_v1.ipynb) and [YASA notebook](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/2f2bccad5bb0808d24d09dc231cee78fe66a34dc/experiments/dalya/notebooks/Dalya_YASA_Full_AE_Clean_v3.ipynb) reconstruct metrics/plots from saved predictions and artifacts. The source states YASA predictions were checked across all five folds/360,621 epochs within 1e-5 of the original metrics. This does not mean full training was independently rerun from scratch with the cleaned notebooks. The original artifacts are needed; the [source README](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/2f2bccad5bb0808d24d09dc231cee78fe66a34dc/experiments/dalya/README.md) states that dependency. Pooled metrics above match Dalya's retained comparison CSV. None of these variants was evaluated on the final hold-out.

## 8. Earlier / incompletely specified team evidence

These rows are kept because rejected and exploratory work belongs in the log. They are not silently promoted into paired, independently verified A–E comparisons, and are not used to select a model after hold-out.

| Reported ID | Scope / configuration | Reported kappa | Accuracy | Macro-F1 | Evidence limit / decision |
|---|---|---|---|---|---|
| EXP-00 | Reported 68 subjects / 133 recordings; original balanced Welch RF | 0.727 | 0.872 | 0.650 | Baseline; exact A–E membership, aggregation and fold spread not supplied |
| EXP-01 | Reported 68/133; band-pass 0.5–40 Hz | 0.728 | 0.872 | 0.650 | Legacy configured result; fixed-fold match not confirmed; no adoption inferred |
| EXP-02 | Reported 68/133; band-pass 0.3–40 Hz | 0.728 | 0.872 | 0.654 | Legacy configured result; fixed-fold match not confirmed; no adoption inferred |
| EXP-03 / early selective wavelet | 4 subjects / 8 recordings / 22,240 epochs; selective db4 D1 soft threshold, level 5, 0.5 lambda | 0.800 (raw control 0.809) | 0.900 (raw 0.904) | 0.741 (raw 0.746) | Not kept: worse than matched raw EEG control; different cohort; no fold spread supplied |
| WAV-68-01 | 68 subjects / 133 recordings; EEG-only db4 soft thresholding; 11 baseline features | 0.6784 | 0.8374 | 0.6467 | Reported rejected; five fixed subject folds stated but A–E identity/aggregation/spread not verified |
| SWF-01 | Slow-wave-fraction screen, 0.5–2 Hz; 3 subjects / 5 recordings | — | — | — | Signal/feature exploration, not a completed model comparison; no adoption |
| ALPHA-01 | Alpha-occupancy screen, 8–13 Hz; cohort count not recorded | — | — | — | Signal/feature exploration, not a completed model comparison; no adoption |

EXP-03 and Dalya's small-subset wavelet account appear to describe overlapping evidence (same 8 recordings and rounded results); they are not counted as two independent successes/failures. The 68-subject WAV-68-01 is separately reported and must not inherit the small-subset control or metrics. These entries come from the retained team tables/personal logs and progress workbook; missing spreads, execution dates and exact experiment commits remain unrecorded rather than guessed.

The original EXP attribution was not supplied. The cohort, control and protocol differences are retained even when point estimates look close. No request to rerun these legacy alternatives on the final hold-out is implied.

## 9. Signal and sequence diagnostics that informed decisions

### Spectral inspection and filtering

- Near-50-Hz spectra differed strongly between development nights. In three selected N1 inspections, median 48–50 Hz power shares were about 48.47% (SC4611E0), 2.57% (SC4531E0) and 0.50% (SC4141E0), relative to 0.5–50 Hz power. LP40 attenuated that component while retaining nearly all inspected 0.5–30-Hz power. The component's source was not established.
- A label-free selective rule flagged epochs with 48–50 / 0.5–50-Hz power at least 10%: **25,446 / 360,621 epochs (7.06%) in 74 recordings**. Global filtering benefit remained small; the ten most-selected nights split five better / five worse by kappa.
- Within the selected epochs, pooled kappa was 0.524 for F2, 0.533 for global LP40 and 0.538 for SEL40; other epochs gave 0.754, 0.754 and 0.753. Composition differs across subsets, so compare methods within each row. A local gain did not justify a claim of a general filtering benefit.
- Full LP40 was subsequently tested with TC1: mean kappa 0.751 ± 0.022 versus 0.751 ± 0.020; N1 F1 0.223→0.217. The filter was not kept. TC1+SEL40 was not tested.
- A separate three-night slow-variation screen inspected 120-s windows near the 95th percentile of the 0.05–0.30 / 0.05–4-Hz power fraction. A 2-s median trace and selected-window versus median PSD were exploratory checks. They did not identify all artifact causes, establish the absence of artifacts in the corpus, or lead to an additional validated high-pass change. A Wake excursion in SC4351F0 was inspected across channels; it was not a model result.

### Targeted spectral features

The STFT sigma feature measured concentration of within-epoch spindle-band power. A single-recording pilot gave N1/N2 medians 11.4%/18.0%; this was an exploratory example, not diagnostic validation. The added feature raised TC1 kappa slightly, but N1→N2 errors rose 29.12%→29.55%. Burg AR(16) changed band-power estimation while retaining the rest of TC1; its pooled kappa gain was 0.0018 and N1 F1 0.2227→0.2330, with mixed folds. Physiological plausibility alone did not establish a large classification gain.

### Controlled context and representation tests

Keeping the CNN and LSTM fixed, LSTM5 versus LSTM1 increased mean fold kappa by 0.0370 in all five folds and N1 F1 0.3872→0.4548. Changing LSTM5 to Transformer5 gave a smaller gain with one fold worse. Fusion adds both engineered EEG/EOG/EMG descriptors and a projection; their separate contributions have not been isolated. F2 contains 14 EEG descriptors and two non-EEG descriptors. The 64 learned CNN coordinates have no assigned physiological names.

The single-epoch CNN2D used numerical log-PSD spectrograms, not saved plot images: 2-s Hann window, 0.5-s hop, 200-point FFT, 101×57 input, three 16/32/64-channel convolution blocks and a 64-value representation. It had lower pooled kappa/macro-F1 than CNN1D in the tested 12-pass configuration. This does not establish that all 2D networks or spectrogram representations are inferior. CBraMod used frozen, mean-pooled 200-value embeddings; both its LR and MLP heads were below CNN1. No conclusion about full fine-tuning or all EEG foundation models is made.

### A night-level counterexample to relying on epoch kappa alone

SC4501E0 (2,750 eligible epochs, fold D) was selected using participant proximity to median TC1 kappa, before fusion. Reference first sleep was 379.0 min, scored sleep time 393.5 min and Wake between first/last sleep 209.5 min. TC1 gave record kappa 0.756, first sleep 236.5 min and sleep time 363.0 min; LSTM5 gave 0.697, 368.5 min and 476.0 min; Transformer5 gave 0.712, 360.0 min and 499.0 min. Transformer5 overestimated scored sleep by 105.5 min and predicted 209 true Wake epochs as N1. These are scored-interval summaries without lights-off metadata, not validated clinical measurements. Final fusion hold-out night-summary errors were not computed.

## 10. Completed fusion checks — participants, sleep window and head seeds

These are development diagnostics performed before the final hold-out. They reuse the fixed A–E split and the same original fold-specific CNN checkpoints. The source Colab output blocks and manuscript tables were supplied; the two combined development-diagnostic JSON files themselves were not supplied for an independent full-byte audit. No missing date is inferred from the consolidation date.

### Direct participant comparison, seed 0

Fusion versus Transformer5: **38 participants improve, 30 worsen, zero ties; mean paired participant kappa difference +0.0037**. The earlier 50/18 count compares fusion with F2 and must not be substituted. Largest printed gains: SC417 +0.1196, SC453 +0.0664, SC476 +0.0636; largest losses: SC475 −0.0701, SC434 −0.0619, SC474 −0.0352. A positive aggregate margin is not a gain for every participant.

### Full recordings versus the requested sleep ±30-minute evaluation window

Expert labels define the first/last sleep interval and 30-minute margins using original onsets, clipped to recording boundaries. This is a retrospective **CV scoring mask** only: no new predictions, feature extraction or training. Full-recording context stays unchanged. All 133 recordings had annotated sleep. The window retains **168,696 epochs**, including all 112,280 sleep epochs and 56,416 Wake epochs; it removes 191,925 Wake epochs.

| Scope | Model | Epochs | Fold kappa mean ± SD | Pooled kappa | Macro-F1 | Accuracy | Balanced accuracy |
|---|---|---:|---:|---:|---:|---:|---:|
| Complete | Transformer5 | 360,621 | 0.7741 ± 0.0178 | 0.7739 | 0.7484 | 0.8835 | 0.8064 |
| Complete | Fusion | 360,621 | 0.7787 ± 0.0174 | 0.7787 | 0.7542 | 0.8864 | 0.8113 |
| Sleep ±30 min | Transformer5 | 168,696 | 0.6892 ± 0.0366 | 0.6920 | 0.7365 | 0.7667 | 0.7791 |
| Sleep ±30 min | Fusion | 168,696 | 0.6921 ± 0.0384 | 0.6951 | 0.7412 | 0.7688 | 0.7851 |

Removing easy distant Wake changes prevalence and evaluated difficulty; lower window scores do not mean training changed. Published sleep-window scores should be compared with this supplementary protocol, with cohort, channels and context differences stated. The full-recording 0.7787 must not be used as if it were our sleep-window result. This check covers the two Transformer candidates, not every historical alternative. A label-based crop is not used to remove required hold-out predictions.

| Model | Fold | Window epochs | Kappa | Macro-F1 | Accuracy | Balanced accuracy |
|---|---|---:|---:|---:|---:|---:|
| Transformer5 | A | 30,625 | 0.6278 | 0.6985 | 0.7139 | 0.7516 |
| Transformer5 | B | 37,643 | 0.7105 | 0.7418 | 0.7827 | 0.7765 |
| Transformer5 | C | 33,140 | 0.7167 | 0.7494 | 0.7858 | 0.7871 |
| Transformer5 | D | 30,986 | 0.6830 | 0.7272 | 0.7604 | 0.7693 |
| Transformer5 | E | 36,302 | 0.7079 | 0.7571 | 0.7826 | 0.7999 |
| Fusion | A | 30,625 | 0.6284 | 0.7039 | 0.7122 | 0.7630 |
| Fusion | B | 37,643 | 0.7238 | 0.7569 | 0.7926 | 0.7936 |
| Fusion | C | 33,140 | 0.7091 | 0.7499 | 0.7789 | 0.7903 |
| Fusion | D | 30,986 | 0.6851 | 0.7256 | 0.7635 | 0.7618 |
| Fusion | E | 36,302 | 0.7141 | 0.7628 | 0.7870 | 0.8090 |

### Three paired head seeds

| Model | Head seed | Fold mean kappa | Fold SD | Pooled kappa | Macro-F1 | Accuracy | Balanced accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fusion | 0 | 0.7787 | 0.0174 | 0.7787 | 0.7542 | 0.8864 | 0.8113 |
| Fusion | 1 | 0.7704 | 0.0300 | 0.7698 | 0.7465 | 0.8809 | 0.8113 |
| Fusion | 2 | 0.7743 | 0.0172 | 0.7741 | 0.7508 | 0.8835 | 0.8085 |
| Transformer5 | 0 | 0.7741 | 0.0178 | 0.7739 | 0.7484 | 0.8835 | 0.8064 |
| Transformer5 | 1 | 0.7649 | 0.0412 | 0.7639 | 0.7396 | 0.8777 | 0.8035 |
| Transformer5 | 2 | 0.7660 | 0.0227 | 0.7657 | 0.7423 | 0.8789 | 0.8035 |

Seeds 1/2 add 20 fits to the original seed-0 fits, with the CNNs frozen, fixed 12-pass head training and fold-fitted F2 scaling. Between-seed summaries of the three **mean-fold kappas** are fusion **0.7745 ± 0.0042** (range 0.7704–0.7787) and Transformer5 **0.7683 ± 0.0050** (range 0.7649–0.7741). These SDs are between seeds, not folds. Encoder-training variability was not measured. Reusing participants/folds does not provide 15 independent CV replications. Seed 0 was the original policy and remained the final policy; the hold-out did not choose a seed.

Fusion minus Transformer5 at matched head seeds:
| Scope | Seed | Delta fold mean kappa | Delta pooled kappa | Delta macro-F1 | Delta accuracy | Delta balanced accuracy |
|---|---:|---:|---:|---:|---:|---:|
| Complete | 0 | +0.0046 | +0.0048 | +0.0058 | +0.0029 | +0.0049 |
| Complete | 1 | +0.0055 | +0.0059 | +0.0069 | +0.0032 | +0.0078 |
| Complete | 2 | +0.0083 | +0.0083 | +0.0084 | +0.0046 | +0.0050 |
| Sleep ±30 min | 0 | +0.0029 | +0.0030 | +0.0047 | +0.0020 | +0.0061 |
| Sleep ±30 min | 1 | +0.0064 | +0.0072 | +0.0066 | +0.0054 | +0.0085 |
| Sleep ±30 min | 2 | +0.0076 | +0.0080 | +0.0072 | +0.0067 | +0.0049 |

Deltas were computed before rounding. Absolute window metrics for seeds 1/2 were not printed and are not fabricated from deltas. All four pooled aggregate metrics favoured fusion at each paired seed in both scopes, but no formal significance or uniform participant gain is claimed.

Recorded development artifacts: `experiments/FUSION_vs_TRANSFORMER5_68_AE_diagnostics.json` and `experiments/HEAD_SEEDS_012_TRANSFORMER5_FUSION_68_AE.json`. Per-fold prefixes are `CNN1_TRANSFORMER5_seed1_68_fixed_AE`, `CNN1_TRANSFORMER5_seed2_68_fixed_AE`, `CNN1_F2_TRANSFORMER5_seed1_68_fixed_AE` and `CNN1_F2_TRANSFORMER5_seed2_68_fixed_AE`. Original seed-0 reports/checkpoints were preserved.

## 11. Decision log — final adopted pipeline and alternatives

| Module | Final choice | Alternatives tested / considered | Rationale and evidence |
|---|---|---|---|
| Data and split | 68 development subjects, both available nights; fixed A–E participant folds | 3-/8-subject exploration; older unconfirmed fold lists | Unseen-participant claim; do not mix nights across training/test; establish a cohort-matched baseline |
| Preprocessing | No added LP40, wavelet denoising or label-defined Wake crop; fixed CNN amplitude scale | LP35/LP40/SEL40, band-pass, wavelets, training-only Wake crop | Filtering gains were small/mixed; preserve full Wake coverage; final inference does not require stage labels |
| Features | 64 CNN coordinates + 16 F2 fields per epoch | 11/14/10 engineered fields, TC1, local sigma, AR16, YASA, frozen CBraMod | Fusion had a small repeatable aggregate development gain; no isolated modality attribution is claimed |
| Feature selection | Pass-through; retain all 80 input values before learned 80→64 projection | Hjorth/entropy ablations in the separate RF branch; extra descriptors | Feature removal hurt that RF branch; it does not prove individual importance in fusion; learned projection is not a hard feature-selection mask |
| Classification / imbalance | CNN then frozen-encoder fusion head; weighted cross-entropy, seed 0 | RF balancing variants, LR, LSTM1/5, Transformer5, CNN2D, CBraMod LR/MLP | Same development split; context control and paired head checks support the chosen pipeline; no hold-out selection |
| Context | Current + up to four consecutive past epochs; masked padding, gap/record resets | No context; previous/next engineered blocks; transition bridge; HMM/Viterbi | Past-only information policy; retain shorter contexts without crossing gaps or recordings |
| Inference | Reload matching frozen weights and saved F2 scaler; official submission writer | Initial course baseline predictor is not the neural final pipeline | Verified on development; predictor receives no stage labels; emit every eligible hold-out epoch |
| Reporting | Kappa with aggregation/spread; macro-F1, balanced accuracy, per-stage errors; separate window/hold-out scopes | Accuracy alone; comparison across mismatched cohorts; informal artifact diagnosis | Wake imbalance, participant variation and N1 false positives remain visible |

The final all-development refit uses the architecture and schedule chosen from development, not a different tuned model. No post-hold-out change is adopted. The proposed CNN64+EOG/EMG-only ablation would be explanatory future work, not evidence already obtained or a reason retroactively claimed for selection.

## 12. Revisions — earlier decisions revisited after later evidence

| Recorded period | Downstream observation / symptom | Earlier decision revisited | What changed | Measured outcome / final decision |
|---|---|---|---|---|
| 2026-10-22 | Relative-only F1 modestly improved aggregate results but discarded absolute band amplitude | Provisional choice of relative-only powers | Evaluate F2 with both absolute and relative powers on the same eight subjects | Subject kappa 0.828±0.054→0.837±0.052; macro-F1 0.758→0.762, N1 F1 slightly lower; F2 replaced F1 |
| 2026-10-29 | Eight-subject exploration was too narrow for the final population claim | Use the first eight subjects as the main comparison cohort | Establish a new 68-subject baseline and explicit common A–E folds | B0 0.728±0.012; remeasure F2 at 0.735±0.017; do not compare absolute scores as a single controlled change |
| 2026-11-02 onward | Global LP40 gave little average gain while contamination and benefit varied by night | A single global filtering decision | Return to signal inspection; audit high-frequency fractions and test SEL40; later test LP40 with TC1 | SEL40 local selected-epoch gains but negligible global change; TC1+LP40 no clear gain; final pipeline unfiltered |
| 2026-11-02 | Temporal context improved the representation relative to single-epoch F2 | Earlier rejection of training-only Wake crop | Remeasure the crop with TC1 instead of assuming the original F2 crop effect transfers | TC1 kappa 0.751→0.750; macro-F1 0.677→0.688 and N1 F1 0.223→0.282; keep as alternative, not primary |
| 2026-11-13 to 2026-11-19 | Hjorth/entropy removals and recording scaling/HMM reduced primary agreement | Simplify the RF feature set or smooth the entire night | Return to the preserved feature/context reference after C9/C10/C14/C15 | C9 mean 0.707 vs C8 0.733; C14 0.745/C15 0.723 vs C12 0.755; failed changes not adopted |
| 2026-11-19 and subsequent development checks | The exploratory series had been closed; peers suggested complementary handcrafted information and spectrogram input | Earlier closure after frozen CBraMod MLP | Reopen for two defined strategies, then verify the small fusion gain by participants/head seeds | Fusion original-seed kappa 0.7787±0.0174; CNN2D 0.692±0.034; retain fusion, reject this CNN2D configuration, no broad post-hold-out search |

These revisions record actual earlier choices and subsequent outcomes. They are not fabricated examples, and a rejected revision is not silently removed. Source dates and existing Git history above distinguish when results were recorded from this later team consolidation.

## 13. Final all-development fit and technical inference checks

**Selected model:** `CNN1_F2_TRANSFORMER5_FINAL68_seed0`. Development experiment: `CNN1_F2_TRANSFORMER5_68_fixed_AE`. The code/model commit is [c10975593f05ce70442e4ab773df5e93ba4ce673](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/c10975593f05ce70442e4ab773df5e93ba4ce673); original `EXPECTED_SCORE.md` is in [7f97660c9b617026acd39655f0f9d4f49bc98de7](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/7f97660c9b617026acd39655f0f9d4f49bc98de7).

All 68 development subjects / 133 recordings / 360,621 epochs were used, with no Wake crop. CNN and fusion class weights were recalculated from development counts only. CNN fitting took **3.63 min**; it was then frozen. F2 StandardScaler was fitted on all development samples (16 columns); mean, variance, scale, sample count and feature order were saved with the head. CNN64+F2 extraction took **6.24 s**; projection/head fitting took **1.45 min**. These component times exclude reading EDFs and original feature preparation.

**Technical development tests:** SC4002E0 had 2,829 eligible epochs. Fresh EEG and all 16 F2 values agreed with the training inputs; two temporal segments were preserved, with gap resets. Reloaded checkpoints reproduced the in-memory predictions. A restart-safe reload check no longer depends on training-only RAM variables. A separate official-format test exported 64 development rows with `labels=None` and indices 0–63. These are correctness tests on development, not independent performance evaluations.

**Recorded final runtime:** Python 3.13.16; NumPy 2.1.3; scikit-learn 1.6.1; PyTorch 2.14.1+cu130; CUDA 13.0; cuDNN 92800; GPU Tesla T4. The frozen course revision is `5949b723bbd34d172f072446dfcb802ef54b49f7`. Older experiment records can have different Python/package versions; the original scaffold requirements are not claimed to pin this final neural runtime.

**Checkpoint hashes:**

```text
cnn_final.pt     a701d2e60e2d502f6c6ec90ca22b1f4280ac31781ddc32aabd0c778723d27e1a
fusion_final.pt  d4f2d0ff766db81abf7517ecdfbab2c0acd01ef80dbc929eeae5f0c971aad1b4
```

`fusion_final.json` identifies the matching CNN hash; mixing fold/final encoders, heads or scalers is not a supported pipeline. The final source notebook has 80 original cells. The supplied executed copy has 83 cells: appended 6.6–6.8 perform registration checking, hold-out export and scoring without changing those original 80 source cells. All final-training and hold-out-prediction switches are false in the supplied saved copy.

## 14. One-use final hold-out — completed 2026-11-27

| Event | Recorded UTC time / evidence |
|---|---|
| Final code and weights committed | 2026-11-27 13:03:51; model commit c109755 |
| EXPECTED_SCORE committed | 2026-11-27 13:07:28; 7f97660; direct child of the model commit |
| Frozen inference started | 2026-11-27 18:08:51.544659 |
| Prediction CSV completed | 2026-11-27 18:23:10.547296 |
| Saved CSV evaluated | 2026-11-27 18:34:13.321396 |

The official hold-out has ten participants, both nights, **20 recordings / 54,340 eligible epochs**. Frozen inference uses no stage labels as predictor inputs, performs no fitting and retains eligible Wake. Original onset times control context, including resets over gaps. `write_submission()` supplies exactly **`record,epoch,label`**, with zero-based epoch indices in the official loader's eligible-epoch order. No labels are used to crop prediction coverage. The annotations are subsequently used to score the saved CSV through the official scorer.

The instructor's November email permits this optional self-score after registration; it supersedes older wording that told teams not to self-score. The instructor still scores the submitted CSV officially. No candidate comparison, seed choice, threshold adjustment or preprocessing change followed inspection of this hold-out.

**Audit identity:**

```text
model_commit:           c10975593f05ce70442e4ab773df5e93ba4ce673
expected_score_commit:  7f97660c9b617026acd39655f0f9d4f49bc98de7
EXPECTED_SCORE SHA256:  90b4faf17cca36ea66e2487da8bbf935c472b381b27ae1de76f34198a470408c
predictions.csv SHA256: 3bca9c0334a037887ae94516f51810b9ff0e5d779251869a48bb210194c94925
```

`holdout_prediction.json` marks the generation complete, `labels_supplied_to_predictor=false`, `training_performed=false`, and `metrics_computed=false`. The last field applies to the prediction stage; the later evaluation has its own complete `holdout_evaluation.json`. That record marks `inference_rerun=false` and `model_refitted=false`. Matching registration fields, component hashes and CSV SHA identify the same prediction set throughout.

### Pooled metrics

| Metric | Full-precision saved value | Displayed value |
|---|---:|---:|
| cohens_kappa | 0.7880398965717137 | 0.7880 |
| macro_f1 | 0.7897045625931297 | 0.7897 |
| accuracy | 0.8881854987118145 | 0.8882 |
| balanced_accuracy | 0.8502458539479081 | 0.8502 |

### Per-stage results

| Stage | Precision | Recall | F1 | True epochs |
|---|---:|---:|---:|---:|
| W | 0.9977 | 0.9389 | 0.9674 | 37,092 |
| N1 | 0.4132 | 0.8077 | 0.5467 | 3,645 |
| N2 | 0.9039 | 0.7234 | 0.8037 | 8,638 |
| N3 | 0.6830 | 0.9741 | 0.8030 | 1,429 |
| REM | 0.8494 | 0.8071 | 0.8277 | 3,536 |

### Exact confusion counts

Rows are true stages; columns are predictions.

| True / predicted | W | N1 | N2 | N3 | REM | True total |
|---|---:|---:|---:|---:|---:|---:|
| W | 34,825 | 2,226 | 8 | 6 | 27 | 37,092 |
| N1 | 76 | 2,944 | 435 | 9 | 181 | 3,645 |
| N2 | 2 | 1,461 | 6,249 | 629 | 297 | 8,638 |
| N3 | 0 | 5 | 31 | 1,392 | 1 | 1,429 |
| REM | 1 | 489 | 190 | 2 | 2,854 | 3,536 |
| Predicted total | 34,904 | 7,125 | 6,913 | 2,038 | 3,360 | 54,340 |

### Per-participant results

| Participant | Epochs | Accuracy | Kappa | Macro-F1 | Balanced accuracy |
|---|---:|---:|---:|---:|---:|
| SC408 | 5,430 | 0.9217 | 0.8490 | 0.7906 | 0.8512 |
| SC416 | 5,371 | 0.9231 | 0.8535 | 0.7960 | 0.8946 |
| SC424 | 5,410 | 0.9442 | 0.8849 | 0.7984 | 0.8900 |
| SC432 | 5,305 | 0.9003 | 0.8130 | 0.6302 | 0.6467 |
| SC440 | 5,420 | 0.8330 | 0.6814 | 0.7320 | 0.8205 |
| SC448 | 5,760 | 0.8733 | 0.7735 | 0.7546 | 0.8158 |
| SC456 | 5,502 | 0.9051 | 0.8191 | 0.8011 | 0.8612 |
| SC464 | 5,470 | 0.8713 | 0.7317 | 0.7460 | 0.8301 |
| SC472 | 5,088 | 0.8703 | 0.7505 | 0.7702 | 0.7957 |
| SC480 | 5,584 | 0.8413 | 0.7163 | 0.6757 | 0.7945 |

Participant kappa mean is **0.7873**, sample SD **0.0669**, minimum **0.6814**, maximum **0.8849**, n=10. This is not a five-fold CV spread. The hold-out contains 68.26% true Wake (37,092 epochs); pooled accuracy should be read with stage measures and kappa. N1 recall 80.77% has precision only 41.32%: 2,944 of 7,125 N1 calls are correct. True Wake contributes 2,226 false N1 calls and N2 another 1,461. N3 recall is 97.41%, but precision 68.30%; 629 N2 epochs are called N3. These limitations are retained without using the test result to tune the model.

The instructor reports hold-out ages 25–88, unlike the younger first 20 dataset subjects used in many small-cohort comparisons. This is a descriptive result on ten reserved participants from one corpus, not external/clinical validation or a claim of exceeding human agreement.

### Per-recording coverage

| Participant | Night 1 | Epochs | Night 2 | Epochs | Total |
|---|---|---:|---|---:|---:|
| SC408 | SC4081E0 | 2,796 | SC4082E0 | 2,634 | 5,430 |
| SC416 | SC4161E0 | 2,621 | SC4162E0 | 2,750 | 5,371 |
| SC424 | SC4241E0 | 2,700 | SC4242E0 | 2,710 | 5,410 |
| SC432 | SC4321E0 | 2,689 | SC4322E0 | 2,616 | 5,305 |
| SC440 | SC4401E0 | 2,630 | SC4402E0 | 2,790 | 5,420 |
| SC448 | SC4481F0 | 2,880 | SC4482F0 | 2,880 | 5,760 |
| SC456 | SC4561F0 | 2,702 | SC4562F0 | 2,800 | 5,502 |
| SC464 | SC4641E0 | 2,680 | SC4642E0 | 2,790 | 5,470 |
| SC472 | SC4721E0 | 2,342 | SC4722E0 | 2,746 | 5,088 |
| SC480 | SC4801G0 | 2,774 | SC4802G0 | 2,810 | 5,584 |

The original CSV was checked for exact header, class vocabulary, 20 unique recordings, ten correct subject IDs, consecutive indices per recording, no duplicate keys and 54,340 rows. Its SHA agrees with both audit records. Matrix column sums match its prediction counts, all global/per-stage metrics reproduce from the integer matrix, and participant counts/weighted accuracy/sample SD agree. This is a read-only algebraic/file audit, not fresh neural inference or an independent reannotation.

**Generated final artifacts** are in the original data folder under `submissions/CNN1_F2_TRANSFORMER5_FINAL68_seed0/`: `predictions.csv`, `holdout_prediction.json`, `holdout_evaluation.json`, `holdout_confusion.png` and `per_record/` prediction records. Component weights/JSON/scaler and technical checks are separately stored under `final_models/CNN1_F2_TRANSFORMER5_FINAL68_seed0/`. These runtime paths identify generated evidence, not a claim that those folders have already been uploaded into the repository root. The model/registration commits above are already published; later artifact publication should preserve the exact CSV and weights.

## 15. Contributors, source dependencies and remaining scope

| Contributor | Recorded work | Review / evidence |
|---|---|---|
| Helena Fortuny | Training-only crop, filtering/imbalance and feature-ablation series C2–C15 including C11b; temporal RF variants, recording scaling and HMM; proposed spectrogram input | Personal log and retained notebook at H; detailed methods supplemented by supplied workbook |
| Vicente Soares | Data pilots, shared A–E setup, feature/signal studies, LR/RF/neural comparisons, frozen CBraMod tests, fusion/CNN2D implementation, participant/window/seed diagnostics, final refit and registered hold-out inference/evaluation | Personal log, frozen code and actual final JSON/CSV; final model choice reported as agreed by the team |
| Dalya Yousif | Early wavelet and signal-feature exploration; four N1-targeted changes, YASA spindle features; proposed fusion of handcrafted and CNN representations | Nested experiments/dalya log/README/notebooks and comparison CSV at D |

ChatGPT assisted code drafting, debugging, result checking, log consolidation and report editing. The team ran the experiments and provided the recorded outputs. A per-run independent reviewer was not recorded consistently and is not invented. The private individual peer-evaluation/reflection belongs in the course's private submission route, not this public results log.

### Reproduction boundaries

- Main V configurations have explicit IDs/cells, matching fold-specific encoders and saved reports/checkpoints. The pinned final notebook provides training definitions and frozen inference. Data and caches are external and should not be committed as raw EDF/cache payloads.
- H's current notebook and D's cleaned notebooks have declared external cached-artifact dependencies. Retained logs and outputs are not a claim of an independently completed clean-room retraining of every historical alternative.
- The final neural runtime is recorded above. The course's original requirements files are not by themselves a complete lock for the final PyTorch environment; the final repository README/environment documentation must explain that runtime and the entry point.
- The final `RESULTS.md` is intended for `main`; personal logs and the original model/expected-score commits remain retained as evidence. Integrating documentation does not create a new trained model or alter its registered identity.

### Not executed / future work

The 33-feature TC1 neural fusion, EEG-only versus EOG/EMG-only fusion ablations, a CNN2D temporal head, CBraMod fine-tuning and external-dataset testing were not completed and have no claimed results here. The later suggestion to test CNN64 + only the two non-EEG F2 fields is a useful explanatory ablation, but it was not used to choose the frozen model and is recorded as future work. No additional hold-out predictions or post-hold-out model changes are planned as part of final documentation.

### Closing interpretation

The largest controlled learned-context gain came from LSTM1→LSTM5. Fusion's smaller aggregate development gain persisted across three head seeds conditional on the same CNNs, with mixed participant effects and no significance claim. The tested filtering, wavelet, feature-removal, HMM, frozen-foundation-model and CNN2D alternatives preserve negative evidence. The chosen seed-0 fusion was fixed and registered before its final self-scored hold-out kappa **0.7880**; its N1 false positives, participant spread, repeated-development-selection effect and lack of clinical/external validation remain explicit limitations.
