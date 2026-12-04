# Sleep-EDF sleep staging — CM2013, Team T1

**Team:** Vicente Soares, Helena Fortuny and Dalya Yousif.

We classify 30-second polysomnography epochs into Wake (W), N1, N2, N3 and REM. Our selected pipeline combines a CNN representation of EEG with handcrafted EEG, EOG and EMG features, then uses a Transformer to include recent temporal context.

The final model is **`CNN1_F2_TRANSFORMER5_FINAL68_seed0`**. It was fitted on all 68 development participants after model selection, registered before hold-out prediction, and evaluated once on the 10 reserved participants.

## Results and evaluation protocol

| Evaluation | Participants | Recordings | Epochs | Cohen's kappa | Macro-F1 | Accuracy | Balanced accuracy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Development: pooled out-of-fold predictions, full recordings | 68 | 133 | 360,621 | 0.7787 | 0.7542 | 0.8864 | 0.8113 |
| Development: same predictions, sleep period ±30 minutes | 68 | 133 | 168,696 | 0.6951 | 0.7412 | 0.7688 | 0.7851 |
| Final hold-out: full recordings, team self-evaluation | 10 | 20 | 54,340 | 0.7880 | 0.7897 | 0.8882 | 0.8502 |

The registered expected score is **mean fold kappa 0.7787 ± 0.0174**, with SD across five fixed participant-wise folds A–E. Both nights of a participant stay in the same fold. The mean fold score and the pooled score are different aggregations, even when they round to the same value. For the sleep-period window, mean fold kappa is 0.6921 ± 0.0384.

Development comparisons use identical test epochs and folds. Learned components, including F2 standardisation and the CNN encoder, are fitted using the training participants of each fold. The final refit uses all development participants. The hold-out is excluded from model selection and fitting.

Full-recording evaluation includes long Wake periods. The additional sleep-period evaluation selects epochs between the first and last annotated sleep epoch, with up to 30 minutes of Wake on either side, separately for each recording. This mask is applied to existing development predictions using expert test-fold labels; it is not a hold-out preprocessing rule. Published results using other participants, channels or evaluation protocols are not directly interchangeable with our scores.

Read **[RESULTS.md](RESULTS.md)** for the consolidated experiment log, rejected alternatives, comparisons between team members, seed checks, final selection and hold-out audit. The hold-out metrics above are the team's permitted self-evaluation; instructor scoring is separate.

## Files on the main branch

| Item | Location |
| --- | --- |
| Fresh-session reload entry point | [`notebooks/reload_final_colab.ipynb`](notebooks/reload_final_colab.ipynb) |
| Original registered research notebook | [`final_model/capstone_viggy_v2_final.ipynb`](final_model/capstone_viggy_v2_final.ipynb) |
| Reload helper | [`tools/reload_final.py`](tools/reload_final.py) |
| Reload validation evidence | [Synthetic checks](reproduction/PORTABLE_RELOAD_VALIDATION.json), [real development recording](reproduction/REAL_DEVELOPMENT_RELOAD_CHECK.json) |
| Frozen weights, scaler and training records | [`final_model/CNN1_F2_TRANSFORMER5_FINAL68_seed0/`](final_model/CNN1_F2_TRANSFORMER5_FINAL68_seed0/) |
| Registered expected score | [`EXPECTED_SCORE.md`](EXPECTED_SCORE.md) |
| Original hold-out submission | [`predictions.csv`](predictions.csv) |
| Evaluation, confusion matrix and executed notebook | [`evaluation/`](evaluation/) |

The copied files on `main` match the original registered model package and saved evaluation artifacts. The immutable links below preserve the evidence of registration before hold-out prediction.

## Final model and registration

The following links use immutable commits, so they continue to identify the originally registered files after branch integration:

| Item | Registered source |
| --- | --- |
| Final code and weights commit | [`c10975593f05ce70442e4ab773df5e93ba4ce673`](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/commit/c10975593f05ce70442e4ab773df5e93ba4ce673) |
| Final notebook — project entry point | [`final_model/capstone_viggy_v2_final.ipynb`](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/c10975593f05ce70442e4ab773df5e93ba4ce673/final_model/capstone_viggy_v2_final.ipynb) |
| Model manifest | [`final_model/MODEL_MANIFEST.json`](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/c10975593f05ce70442e4ab773df5e93ba4ce673/final_model/MODEL_MANIFEST.json) |
| Checkpoints and training metadata | [`final_model/CNN1_F2_TRANSFORMER5_FINAL68_seed0/`](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/tree/c10975593f05ce70442e4ab773df5e93ba4ce673/final_model/CNN1_F2_TRANSFORMER5_FINAL68_seed0) |
| Expected score, committed before prediction | [`EXPECTED_SCORE.md` at `7f97660c9b617026acd39655f0f9d4f49bc98de7`](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/7f97660c9b617026acd39655f0f9d4f49bc98de7/EXPECTED_SCORE.md) |

The expected-score commit is a direct child of the model commit. Registration took place on 27 November 2026 at 13:07 UTC, before hold-out prediction started at 18:08 UTC. The model, preprocessing, class order and inference rules were fixed before those predictions.

The root `track_sleep_edf.ipynb`, `requirements.txt`, `requirements-real.txt` and `requirements-lock.txt` originate from the course scaffold. [`requirements-final.txt`](requirements-final.txt) records the final pipeline’s eight direct package versions. Use the fresh-session companion below to reload the selected pipeline; the registered research notebook remains unchanged. The older `final_model/README.md` documents preparation of the registration package; this root README documents the completed project workflow.

## Pipeline stages

| Stage | Final configuration |
| --- | --- |
| Preprocessing and epoch alignment | EEG Fpz–Cz, 100 Hz, 3,000 samples per 30-second epoch; original epoch times retained. No additional LP40 filter or label-dependent Wake cropping in the selected pipeline. |
| Learned features | A 1D CNN produces 64 EEG features per epoch. After CNN training, this encoder is frozen for fusion training. |
| Handcrafted features | F2 has 16 features: five absolute and five relative EEG band powers, three Hjorth parameters, spectral entropy, EOG movement and EMG RMS. Band powers use Welch. |
| Feature configuration and scaling | The fixed F2 configuration is retained. A StandardScaler is fitted inside each training fold; its final counterpart is fitted on development data and saved with the fusion checkpoint. |
| Classification | The 64 CNN and 16 F2 values are concatenated into 80 values, projected to 64 dimensions, and passed to a Transformer with four attention heads and one encoder layer. |
| Temporal context | Current epoch plus up to four preceding consecutive epochs of the same recording. No future epochs. Padding is masked; context resets at recording boundaries and gaps. |
| Inference and reporting | Reload saved CNN, fusion weights and F2 scaler; predict in class order `W, N1, N2, N3, REM`; export `record,epoch,label` using the course submission interface. |

EEG enters the CNN in microvolts divided by 100, using the conversion and float32 casting order implemented in the registered notebook. F2 features are calculated separately from the signal using the course feature definitions. The saved scaler and feature order must accompany the weights.

CNN training and fusion-head training each use 12 passes, seed 0, batch size 256, AdamW with learning rate 0.001 and weight decay 0.0001, and class-weighted cross-entropy. Training class weights are computed from the corresponding training data. No additional HMM or prediction-bridging step is used in the final model.

## Recommended fresh-session reload

Open [`notebooks/reload_final_colab.ipynb`](notebooks/reload_final_colab.ipynb) in Colab. This is a technical companion to the original registered notebook. It reads an explicit list of unchanged class/function definitions from that notebook after checking its SHA-256, and reloads the original checkpoints and scaler. It does not execute the original notebook’s training cells.

The companion separates frozen inference from the research notebook’s historical data/cache checks. In particular, EDF modification timestamps and the name of the all-development EEG cache are not inputs to this reload. The original notebook, weights, `EXPECTED_SCORE.md` and `predictions.csv` are preserved.

### Required inputs for this reload

- Clone/download the `main` repository, including its registered notebook, checkpoints, helper sources and saved evaluation artifacts.
- Install [`requirements-final.txt`](requirements-final.txt). The notebook performs this step and runs model commands in fresh Python subprocesses. The original training used Colab/Tesla T4; CPU is also supported for the technical reload check.
- For the development check, provide **one actual development PSG EDF and its matching hypnogram**, for example `SC4002E0-PSG.edf` and `SC4002EC-Hypnogram.edf`. The files may sit below your `CM2013_data/train/` folder. Source: [shared development EDF folder](https://drive.google.com/drive/folders/1qIy7y_5UOSzplHNpx4L_m762qlXQl6Hq).

The reload does not need the 133 feature-cache files, historical CNN fold weights or saved fold reports. Those files remain necessary for the separate historical training/comparison workflow described below. Source data may be read-only; the technical report is written separately under Colab’s `/content/reproduction_checks/`.

### Run the companion

1. Run the notebook’s repository/environment setup cell. It clones `main` and installs the recorded direct dependencies.
2. Run the saved-artifact verification cell. It checks original file hashes, saved CSV coverage and the algebraic consistency of the saved hold-out confusion counts and metrics. It does not read hold-out EDFs or generate predictions.
3. Mount your Drive, set `DATA_ROOT` to the location of development EDFs, and keep `RECORD="SC4002E0"` or choose another registered development recording. Run the development check. Its default is 64 eligible epochs; use `MAX_EPOCHS=0` to check the complete selected recording.
4. Confirm `"status": "passed"` and download the newly generated JSON technical report. The predictor receives `labels=None`. This is a reload/interface test, **not a new accuracy estimate** on data that trained the final model.

The same commands can be run from a terminal at the repository root:

```bash
python -m pip install -r requirements-final.txt
python tools/reload_final.py verify
python tools/reload_final.py check-development --data-root /path/to/CM2013_data/train --record SC4002E0 --max-epochs 64 --report /path/to/new_reload_check.json
```

The report path must be new; existing reports and the protected final-model/evaluation folders are not overwritten. The development command rejects the ten hold-out participant IDs. There is no training command or hold-out prediction command in this companion.

### Validation status

[`PORTABLE_RELOAD_VALIDATION.json`](reproduction/PORTABLE_RELOAD_VALIDATION.json) records the local technical tests: strict checkpoint loading; an end-to-end synthetic EDF with a time gap; equality after changing EDF timestamps; context, padding and future-epoch checks; CSV interface; and protected-output checks. These passed with the recorded scientific package versions and PyTorch 2.14.1+cpu on Python 3.12.14. The original GPU training used Python 3.13.16/PyTorch 2.14.1+cu130.

[`REAL_DEVELOPMENT_RELOAD_CHECK.json`](reproduction/REAL_DEVELOPMENT_RELOAD_CHECK.json) records a successful CPU check of the reload companion in a fresh Python process on 30 November 2026. It covered all 2,829 eligible epochs of development recording `SC4002E0`. The PSG EDF and hypnogram matched the published dataset checksums. Two independent model reloads gave identical predictions, without supplying reference stage labels to the predictor or using the historical feature caches.

This check verifies frozen inference and the CSV interface on a real recording. It did not train a model, rerun cross-validation or generate new hold-out predictions. A fresh GPU Colab run was outside the scope of this check; numerical results may differ across package builds and hardware.

## Original research notebook and development dependencies

The following sections document the original research workflow and its training/comparison inputs. Its Section 6.1 retains an old assertion against a timestamp-derived EEG cache filename; a fresh copy of the EDFs can therefore be rejected there. For frozen-model reload, use the companion above rather than renaming caches or bypassing provenance checks in the registered notebook.


### Required files

The registered notebook resumes the team's original Colab workflow. **It requires the development data, feature caches and saved fold reports; cloning this repository into an empty Drive folder is insufficient.** Raw EDF files and the development cache bundle are available in the shared **[CM2013_data folder on Google Drive](https://drive.google.com/drive/folders/13ABLp2VukADePserdlCukJBxLrv86mLI)**.

The folder listing and sample cache, report and EDF entries were accessible without signing in when checked on 29 November 2026. The notebook checks recording counts, feature order, fold assignments and data signatures during setup; this access check is not a checksum audit of every shared data file.

Set `DATA` in Section 1.1 to your own `CM2013_data` folder. Its required contents are:

| Location relative to `DATA` | Contents and purpose |
| --- | --- |
| `train/` | The 133 development PSG EDF files and matching hypnograms for the 68 development participants. The notebook locates recordings recursively. |
| `cache/viggy/` | The 133 original `_cache_viggy_b0_features_*.pkl` files. Section 1 rebuilds F2 and restores the original epoch ordering from these files. |
| `cache/viggy/viggy_epoch_times_68_v1.json` | Saved original epoch times, when available. Section 1 can reconstruct this cache from development annotations. |
| `experiments/F2_68_fixed_AE_fold_A.json` through `..._fold_E.json` | Original F2 fold reports. They supply runtime versions, recording order, labels and the fixed A–E fold assignment checked by Section 1. |
| `experiments/CNN1_68_fixed_AE_fold_A.json` | Original CNN training metadata checked by Section 6.1. |
| `experiments/CNN1_F2_TRANSFORMER5_68_fixed_AE_fold_A.json` | Original fusion metadata, F2 signature and training configuration checked by Section 6.1. |
| `final_models/CNN1_F2_TRANSFORMER5_FINAL68_seed0/` | Copy the registered `cnn_final.pt`, `cnn_final.json`, `fusion_final.pt` and `fusion_final.json` here from the checkpoint folder linked above. |

For experiment comparisons, also retain the corresponding saved fold predictions, JSON reports and CNN fold checkpoints in `experiments/`. Additional historical experiments have their own caches. Their dependencies and provenance are recorded in `RESULTS.md` and the contributors' notebooks.

### Prepare a separate research working folder

1. Open the shared Drive folder. Reader access lets you inspect and download the source files.
2. Download the required `train/`, `cache/viggy/` and `experiments/` contents and place them in a writable `CM2013_data` folder in your own Drive, preserving their relative paths. You can review the saved GitHub results without copying these data.
3. Copy the four registered final model files into your own `final_models/CNN1_F2_TRANSFORMER5_FINAL68_seed0/` folder, as listed above. The notebook writes development-check reports beside those files, so this working folder needs write access.
4. In Colab, mount your Drive and set `DATA` in Section 1.1 to that working folder, for example `/content/drive/MyDrive/CM2013_data`.
5. Follow the development-only reload sequence below, keeping final training and hold-out prediction disabled. The completed hold-out artifacts are already available in this repository.

Useful source folders: [development EDF files](https://drive.google.com/drive/folders/1qIy7y_5UOSzplHNpx4L_m762qlXQl6Hq), [feature caches](https://drive.google.com/drive/folders/17vjhUyFbYMfiJN8aWzr3MygN3-robO2P), and [experiment reports](https://drive.google.com/drive/folders/1E1eHar79t1Z5iVhXq_6pis_szQkOKJr4).

### Runtime

Use Google Colab with a GPU; the final run used a Tesla T4. Section 1 checks the scientific package versions against the original F2 metadata, fetches the course code at revision `5949b723bbd34d172f072446dfcb802ef54b49f7`, and requests a runtime restart if imported packages conflict with the required versions. Follow that restart instruction before continuing.

The recorded final training environment was:

| Component | Recorded version |
| --- | --- |
| Python | 3.13.16 |
| NumPy | 2.1.3 |
| SciPy | 1.16.3 |
| pandas | 2.2.3 |
| Matplotlib | 3.10.0 |
| scikit-learn | 1.6.1 |
| MNE | 1.13.2 |
| imbalanced-learn | 0.14.2 |
| PyTorch | 2.14.1+cu130 |
| CUDA / GPU | 13.0 / Tesla T4 |

The scientific package versions are recorded in the executed notebook's Section 1.3 output; the two final training JSON files record the Python, NumPy, scikit-learn and PyTorch/CUDA versions relevant to their respective training stages. The original F2 fold metadata supplies the feature-extraction versions checked by Section 1. The scaffold `requirements-lock.txt` is not a lock file for the final neural model and does not include its PyTorch dependency. A different package build or hardware setup can affect numerical reproduction; keep the recorded versions and fixed seed when reproducing training.

### Original Section 6 reload sequence (historical provenance checks)

1. Open the registered final notebook in Colab and select a GPU runtime.
2. Mount your Drive and set `DATA` in Section 1.1. Run Section 1 through “session ready” to restore development features, original times and folds.
3. Execute the following model-definition and preparation cells in notebook order: **5.1, 5.11, 5.12, 5.15, 5.17 and 5.24**. Keep their training/test switches disabled. In **5.12**, `RUN_CNN_CACHE_68=True` prepares or reopens the EEG array; it does not train a model. This array contains approximately 4.3 GB of float32 samples, in addition to the EDF files and temporary copies.
4. Execute **6.1–6.5** with `RUN_FINAL_TRAIN_68=False` and `RUN_HOLDOUT_PREDICT_68=False`. Cells 6.2 and 6.3 define training/scaler helpers while their training calls stay disabled. Cell 6.4 reloads the existing checkpoints and checks inference on development recording `SC4002E0`. Cell 6.5 checks the submission interface on 64 development epochs.
5. Check the printed validation results and generated technical-check JSON files. The development checks verify feature alignment, context resets, checkpoint reload and CSV formatting.

The saved technical checks passed on 2,829 development epochs: recalculated EEG/F2 inputs matched the training inputs, context restarted across gaps, and reloaded checkpoints produced identical predictions. The CSV interface check passed with `labels=None` and columns `record,epoch,label`.

The [latest executed notebook](evaluation/capstone_viggy_v2_holdout.ipynb) also contains Sections 6.6–6.8 for registration verification, the original hold-out prediction and subsequent scoring. The registered notebook ends at Section 6.5. **The completed hold-out run is reviewed through its saved CSV and audit files. Keep hold-out prediction disabled.**

### Reproduce development training and comparisons

Reproduction of training is a separate development-only operation; it is not required to reload the submitted model. Use a separate working copy and output folder so the registered checkpoint files remain intact.

| Reported experiment | Notebook configuration |
| --- | --- |
| CNN1D, one epoch | Section 5.14, `RUN_CNN1_68`; trains one encoder/classifier per fixed development fold. |
| CNN64 → Transformer5 | Sections 5.17–5.18, `RUN_CNNTRANSFORMER_68`; uses the corresponding fold's frozen CNN. |
| CNN64 + F2 → Transformer5 | Sections 5.24–5.25, `RUN_CNNF2_68`; fits F2 scaling within the training fold and uses its frozen CNN. |
| Participant comparisons and sleep-period metrics | Section 5.28; reads saved out-of-fold predictions, without another model fit. |
| Additional head seeds | Section 5.29; repeats the two heads with seeds 1 and 2 while keeping each fold's CNN fixed. This measures head-training variability, not variability of the entire CNN pipeline. |
| Final development refit | Sections 6.1–6.3 document the completed all-development-data fit. The submitted weights are the registered seed-0 artifacts linked above. |

The notebook identifies the remaining Random Forest, AR, sigma, LSTM, CNN2D and CBraMod configurations in Section 5 and earlier development cells. `RESULTS.md` maps experiment identifiers to their source revisions and records limitations of historical cached runs. Repeated development comparisons guided model selection; this was not nested cross-validation.

## Hold-out submission and audit

The completed submission is **`predictions.csv`**, containing 54,340 rows for all 20 published hold-out recordings, including long Wake periods. Its columns are `record,epoch,label`; epoch identifiers are zero-based within each recording according to the course loader. A class prediction is present for every eligible hold-out epoch.

SHA-256 of the submitted CSV:

```text
3bca9c0334a037887ae94516f51810b9ff0e5d779251869a48bb210194c94925
```

The submission CSV is available at the repository root, and its [supporting audit artifacts are in `evaluation/`](evaluation/). Their original Drive location is `CM2013_data/submissions/CNN1_F2_TRANSFORMER5_FINAL68_seed0/`:

| File | Purpose |
| --- | --- |
| [`predictions.csv`](predictions.csv) | The original submission predictions. |
| [`holdout_prediction.json`](evaluation/holdout_prediction.json) | Prediction-time registration, checkpoint hashes, recording coverage and CSV checksum. Its `metrics_computed: false` describes the prediction phase. |
| [`holdout_evaluation.json`](evaluation/holdout_evaluation.json) | Subsequent scoring of that saved CSV, with global, stage and participant metrics and the confusion matrix. No inference rerun or model refit. |
| [`holdout_confusion.png`](evaluation/holdout_confusion.png) | Row-normalised confusion matrix from those predictions. |

The consolidated `RESULTS.md` includes the audited hold-out metrics, counts, checksum and chronology. Evaluate the existing CSV when reviewing results; the hold-out must not be used to choose another model or alter the registered pipeline.

Checkpoint SHA-256 values:

| File | SHA-256 |
| --- | --- |
| `cnn_final.pt` | `a701d2e60e2d502f6c6ec90ca22b1f4280ac31781ddc32aabd0c778723d27e1a` |
| `fusion_final.pt` | `d4f2d0ff766db81abf7517ecdfbab2c0acd01ef80dbc929eeae5f0c971aad1b4` |

## Team experiment sources

The consolidated log preserves each contributor's original work and commit history. These links identify the sources used for consolidation:

| Contributor | Source |
| --- | --- |
| Vicente | [Registered final notebook](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/c10975593f05ce70442e4ab773df5e93ba4ce673/final_model/capstone_viggy_v2_final.ipynb) and [historical development log](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/7f97660c9b617026acd39655f0f9d4f49bc98de7/RESULTS.md). |
| Helena | [Experiment notebook](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/297461d95d1839d6cc83cc6ade83ca4e1b3c2fc7/track_sleep_edf.ipynb) and [experiment log](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/297461d95d1839d6cc83cc6ade83ca4e1b3c2fc7/RESULTS.md). |
| Dalya | [Experiment folder, notebooks and documentation](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/tree/2f2bccad5bb0808d24d09dc231cee78fe66a34dc/experiments/dalya) and [experiment log](https://github.com/hel-fortuny/CM2013_SleepEDF_GroupT1/blob/2f2bccad5bb0808d24d09dc231cee78fe66a34dc/experiments/dalya/RESULTS.md). |

Large raw datasets and caches are kept outside the repository. The final report, predictions and repository link form the team assessment submission; presentation slides are submitted separately under the course presentation instructions.
