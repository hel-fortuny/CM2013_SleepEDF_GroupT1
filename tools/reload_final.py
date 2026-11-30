#!/usr/bin/env python3
"""Read-only registered-model review and development-only reload check.

This companion imports an explicit list of unchanged definitions from the
hash-verified registered notebook. It never executes its training cells.
No development cache filenames or EDF modification times enter inference.
"""
from __future__ import annotations

import argparse
import ast
import collections
import csv
import hashlib
import importlib
import importlib.metadata
import json
import math
import re
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

MODEL_ID = "CNN1_F2_TRANSFORMER5_FINAL68_seed0"
COURSE_REVISION = "5949b723bbd34d172f072446dfcb802ef54b49f7"
MODEL_COMMIT = "c10975593f05ce70442e4ab773df5e93ba4ce673"
EXPECTED_COMMIT = "7f97660c9b617026acd39655f0f9d4f49bc98de7"
CLASSES = ["W", "N1", "N2", "N3", "REM"]
HOLDOUT_GROUPS = {
    "SC408", "SC416", "SC424", "SC432", "SC440",
    "SC448", "SC456", "SC464", "SC472", "SC480",
}
NOTEBOOK_PATH = "final_model/capstone_viggy_v2_final.ipynb"
NOTEBOOK_SHA = "9f3b910ba3018604b7f039fe92da0c5ee1304ef61c9f23fb2fc072ec652886d3"
CSV_SHA = "3bca9c0334a037887ae94516f51810b9ff0e5d779251869a48bb210194c94925"
CHECKPOINT_SHAS = {
    "cnn": "a701d2e60e2d502f6c6ec90ca22b1f4280ac31781ddc32aabd0c778723d27e1a",
    "fusion": "d4f2d0ff766db81abf7517ecdfbab2c0acd01ef80dbc929eeae5f0c971aad1b4",
}
COURSE_FILE_SHAS = {
    "src/bsp/__init__.py": "9085cabc4acd8823997d1fd0cec7a14522f7508c408152cea75214f1906c214d",
    "src/bsp/biosignals.py": "4269d9733c7fadf2a97abd0e94c13f63bfec1fb6070f55d33c5950955a6081cd",
    "src/bsp/sleep_pipeline.py": "a9cc1ec301b24a449c0bc986ee36c9b37ac332073251a6cffd98b98fbf631569",
    "src/bsp/metrics.py": "ebe679a66b8a626de450698e13e0e718edb9b8055756ad6d98163542d86095c5",
    "src/bsp/notebook_checks.py": "87664b9dda0a5d834565fead9222ddfff17821499617a5eb9b3dc7d8d6c36977",
    "sleep_edf.py": "1ec02eefc19127ee2b03d6630447d399c9178330897812443e224ae77b75a498",
    "adapter.py": "767315c04bbc1d1b6f4a599f4aa449c660d51dc33d15ce1dc9b0460a4a8e2958",
}
DEFINITIONS = (
    "CNN1Epoca68", "CabecaTransformer68", "CabecaFusaoTransformer68",
    "repor_scaler_final_68", "contexto_gravacao_final_68",
    "carregar_pipeline_final_68", "ler_sinais_psg_final_68",
    "extrair_f2_final_68", "prever_features_final_68",
    "inferir_gravacao_final_68", "encontrar_hyp_final_68",
    "FusionSleepEDFTrack68",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def sha256(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def verify_artifacts(repo):
    """Verify saved registration artifacts; no model inference or EDF access."""
    repo = Path(repo).resolve()
    manifest = read_json(repo / "final_model/MODEL_MANIFEST.json")
    require(manifest["model_id"] == MODEL_ID, "Unexpected model ID")
    require(manifest["components"] == CHECKPOINT_SHAS, "Checkpoint registry differs")
    for entry in manifest["files"]:
        path = repo / entry["path"]
        require(sha256(path) == entry["sha256"], f"Registered file changed: {path}")
    require(sha256(repo / NOTEBOOK_PATH) == NOTEBOOK_SHA, "Registered notebook changed")

    prediction = read_json(repo / "evaluation/holdout_prediction.json")
    evaluation = read_json(repo / "evaluation/holdout_evaluation.json")
    for audit in (prediction, evaluation):
        require(audit["complete"] is True, "Incomplete original audit")
        require(audit["registration"]["model_commit"] == MODEL_COMMIT, "Model commit differs")
        require(audit["registration"]["expected_score_commit"] == EXPECTED_COMMIT,
                "Expected-score commit differs")
        require(audit["registration"]["checkpoint_sha256"] == CHECKPOINT_SHAS,
                "Registered checkpoint hashes differ")
        require(audit["csv_sha256"] == CSV_SHA, "Registered CSV hash differs")
        require(audit["class_order"] == CLASSES, "Class order differs")
    expected = repo / "EXPECTED_SCORE.md"
    require(sha256(expected) == prediction["registration"]["expected_score_sha256"],
            "Original EXPECTED_SCORE.md changed")
    require(sha256(repo / "predictions.csv") == CSV_SHA, "Original predictions.csv changed")

    counts = collections.Counter()
    predicted = collections.Counter()
    with (repo / "predictions.csv").open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        require(reader.fieldnames == ["record", "epoch", "label"], "Incorrect CSV header")
        for row in reader:
            rid = row["record"]
            require(rid[:5] in HOLDOUT_GROUPS, f"Unexpected hold-out record: {rid}")
            require(row["label"] in CLASSES, "Unknown CSV class")
            require(int(row["epoch"]) == counts[rid], f"CSV epoch order/duplicates: {rid}")
            counts[rid] += 1
            predicted[row["label"]] += 1
    require(dict(counts) == prediction["epochs_per_record"], "CSV coverage differs")
    require(sum(counts.values()) == 54340 and len(counts) == 20, "CSV size differs")

    # Algebraic verification of the existing confusion matrix, not new scoring
    # against the original annotations, and not another hold-out prediction.
    cm = evaluation["confusion_counts"]
    require(len(cm) == 5 and all(len(row) == 5 for row in cm), "Invalid confusion dimensions")
    row_sum = [sum(row) for row in cm]
    col_sum = [sum(row[k] for row in cm) for k in range(5)]
    n = sum(row_sum)
    require(n == 54340, "Confusion total differs")
    require(col_sum == [predicted[c] for c in CLASSES], "CSV and confusion marginals differ")
    accuracy = sum(cm[k][k] for k in range(5)) / n
    chance = sum(a * b for a, b in zip(row_sum, col_sum)) / (n * n)
    metrics = {
        "cohens_kappa": (accuracy - chance) / (1 - chance),
        "macro_f1": sum(2 * cm[k][k] / (row_sum[k] + col_sum[k]) for k in range(5)) / 5,
        "accuracy": accuracy,
        "balanced_accuracy": sum(cm[k][k] / row_sum[k] for k in range(5)) / 5,
    }
    for key, value in metrics.items():
        require(math.isclose(value, evaluation["metrics"][key], abs_tol=1e-12),
                f"Saved metric differs from confusion counts: {key}")
    return {
        "status": "passed", "model_id": MODEL_ID,
        "checkpoint_sha256": CHECKPOINT_SHAS, "csv_sha256": CSV_SHA,
        "saved_holdout_epochs": n, "saved_holdout_metrics_from_counts": metrics,
        "new_holdout_prediction": False, "model_training": False,
    }


def load_registered(repo):
    """Load exact registered definitions and weights, without Section 1 caches."""
    repo = Path(repo).resolve()
    verify_artifacts(repo)
    for rel, expected in COURSE_FILE_SHAS.items():
        require(sha256(repo / rel) == expected, f"Reference helper changed: {rel}")
    sys.path.insert(0, str(repo))
    sys.path.insert(0, str(repo / "src"))
    import numpy as np
    import torch
    import mne
    from sklearn.preprocessing import StandardScaler
    sleep_edf = importlib.import_module("sleep_edf")
    sp = importlib.import_module("bsp.sleep_pipeline")
    require(Path(sleep_edf.__file__).resolve() == repo / "sleep_edf.py",
            "A different sleep_edf module is already imported; use a fresh process")
    require(Path(sp.__file__).resolve() == repo / "src/bsp/sleep_pipeline.py",
            "A different bsp module is already imported; use a fresh process")
    namespace = {
        "__name__": "registered_sleep_edf", "Path": Path, "hashlib": hashlib,
        "np": np, "torch": torch, "nn": torch.nn, "mne": mne,
        "StandardScaler": StandardScaler, "sleep_edf": sleep_edf,
        "SleepEDFTrack": sleep_edf.SleepEDFTrack, "sp_final_68": sp,
        "FINAL_DIR_68": repo / "final_model" / MODEL_ID,
        "FINAL_MODEL_ID_68": MODEL_ID, "COURSE_REVISION": COURSE_REVISION,
        "HOLDOUT_GROUPS": HOLDOUT_GROUPS, "RUN_HOLDOUT_PREDICT_68": False,
        "RUN_FINAL_TRAIN_68": False, "_read_json": read_json,
        # Read the already-available file itself. This replaces only temporary
        # copy/Drive retry plumbing; all model/data operations stay unchanged.
        "_local_copy": lambda path, grupo=None: Path(path),
    }
    selected = {}
    notebook = read_json(repo / NOTEBOOK_PATH)
    for cell in notebook["cells"]:
        if cell["cell_type"] != "code":
            continue
        for node in ast.parse("".join(cell["source"])).body:
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in DEFINITIONS:
                require(node.name not in selected, f"Duplicate registered definition: {node.name}")
                selected[node.name] = node
    require(set(selected) == set(DEFINITIONS), "Registered definitions are incomplete")
    for name in DEFINITIONS:
        module = ast.Module(body=[selected[name]], type_ignores=[])
        exec(compile(module, str(repo / NOTEBOOK_PATH), "exec"), namespace)
    pipeline = namespace["carregar_pipeline_final_68"]()
    require(pipeline["hashes"] == CHECKPOINT_SHAS, "Loaded weights differ")
    return namespace, pipeline


def check_development(repo, data_root, record, max_epochs=64):
    """Technical reload on one development EDF, with no accuracy estimate."""
    require(re.fullmatch(r"SC4\d{2}[12][EFG]0", record) is not None, "Invalid record ID")
    require(record[:5] not in HOLDOUT_GROUPS, "This command rejects hold-out subjects")
    require(max_epochs >= 0, "max_epochs must be non-negative; 0 means complete record")
    data_root = Path(data_root).resolve()
    matches = sorted(data_root.rglob(f"{record}-PSG.edf"))
    require(len(matches) == 1, f"Expected one {record}-PSG.edf below {data_root}; found {len(matches)}")
    namespace, pipeline = load_registered(repo)
    np = namespace["np"]
    mc = read_json(Path(repo) / "final_model" / MODEL_ID / "cnn_final.json")["metadata"]
    require(record[:5] in mc["subject_ids"], "Record is not in the registered development cohort")
    psg = matches[0]
    hyp = namespace["encontrar_hyp_final_68"](psg)

    # Copy only the selected development pair to a temporary directory so the
    # unchanged official loader cannot accidentally load neighbouring hold-outs.
    with tempfile.TemporaryDirectory(prefix="sleep_edf_development_") as temp:
        temp = Path(temp)
        for src in (psg, hyp):
            shutil.copyfile(src, temp / src.name)
        track = namespace["FusionSleepEDFTrack68"](cfg={})
        records = track.load(str(temp))
        require(len(records) == 1, "Expected exactly one development recording")
        source = records[0]
        n = len(source.epochs["eeg"])
        used = n if max_epochs == 0 else min(n, max_epochs)
        require(used > 0, "Development recording has no eligible epochs")
        from adapter import Recording
        probe = Recording(
            group=source.group, fs=source.fs,
            epochs={k: v[:used] for k, v in source.epochs.items()},
            labels=None,
            meta={**source.meta, "epoch_onsets_seconds": source.meta["epoch_onsets_seconds"][:used]},
        )
        pred = track.infer(pipeline, probe)
        _, reloaded = load_registered(repo)
        repeated = track.infer(reloaded, probe)
        np.testing.assert_array_equal(pred, repeated)
        csv_path = temp / "development_interface_check.csv"
        track.write_submission([probe], str(csv_path), reloaded)
        with csv_path.open(newline="", encoding="utf-8") as stream:
            reader = csv.DictReader(stream)
            require(reader.fieldnames == ["record", "epoch", "label"], "Development CSV header differs")
            rows = list(reader)
        require(len(rows) == used, "Development CSV length differs")
        require([int(row["epoch"]) for row in rows] == list(range(used)), "Development epoch indices differ")
        require(all(row["record"] == record for row in rows), "Development record IDs differ")
        np.testing.assert_array_equal([row["label"] for row in rows], pred)
    verify_artifacts(repo)
    versions = {}
    for package in ("numpy", "scipy", "pandas", "matplotlib", "scikit-learn", "mne", "torch"):
        versions[package] = importlib.metadata.version(package)
    return {
        "status": "passed", "scope": "development-only technical reload and CSV interface check",
        "model_id": MODEL_ID, "record": record, "loaded_epochs": n,
        "checked_epochs": used, "checkpoint_sha256": pipeline["hashes"],
        "registered_definitions": list(DEFINITIONS), "registered_notebook_sha256": NOTEBOOK_SHA,
        "independent_reloads_identical": True, "labels_supplied_to_predictor": False,
        "development_cache_required": False, "device": str(pipeline["device"]),
        "runtime": versions, "python": sys.version.split()[0],
        "model_training": False, "new_holdout_prediction": False,
        "new_accuracy_estimate": False,
    }


def write_new_report(result, output, repo):
    output = Path(output).resolve()
    repo = Path(repo).resolve()
    require(not output.is_relative_to(repo / "final_model"), "Write technical reports outside final_model/")
    require(not output.is_relative_to(repo / "evaluation"), "Write technical reports outside evaluation/")
    require(output != repo / "predictions.csv", "The submitted CSV is protected")
    require(output.suffix == ".json", "Use a new .json path for technical reports")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as stream:
        json.dump({"checked_at_utc": datetime.now(timezone.utc).isoformat(), **result},
                  stream, indent=2, ensure_ascii=False)
        stream.write("\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("verify", "check-development"))
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--data-root", type=Path)
    parser.add_argument("--record", default="SC4002E0")
    parser.add_argument("--max-epochs", type=int, default=64)
    parser.add_argument("--report", type=Path, help="Optional NEW JSON path; existing files are never overwritten")
    args = parser.parse_args(argv)
    if not __debug__:
        parser.error("Do not run with python -O: the registered definitions contain assertions")
    if args.mode == "verify":
        result = verify_artifacts(args.repo)
    else:
        if args.data_root is None:
            parser.error("check-development requires --data-root pointing to development EDFs")
        result = check_development(args.repo, args.data_root, args.record, args.max_epochs)
    if args.report:
        write_new_report(result, args.report, args.repo)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return result


if __name__ == "__main__":
    main()
