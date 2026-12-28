"""Recompute the headline results of the study from the run records.

Needs Python 3.8 or later and nothing else: no GPU, no downloads, no packages.

    python scripts/verify_results.py
"""
import csv
import hashlib
import json
import random
import sys
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK = ROOT / "code" / "experiments_executed.ipynb"
NOTEBOOK_SHA256 = "0d8ef5f2d2a1d65e974cdbab2d1a8f9002c76ffe5ddb163ebc0684cd2cb2ddd7"
METHODS = ("Full", "LoRA", "QLoRA")
SEEDS = (42, 123, 2024, 7, 99)

# Learning rates of the large encoder in the paper; other rates were only tried
LARGE_RATE = {"Full": 5e-5, "LoRA": 3e-4, "QLoRA": 3e-4}

# Mean test F1 as printed in the paper: (arm, dataset, size) -> Full, LoRA, QLoRA
PAPER_F1 = {
    ("orig", "bc5cdr", "500"): (0.7060, 0.8262, 0.8045),
    ("orig", "bc5cdr", "1000"): (0.8421, 0.8689, 0.8671),
    ("main", "bc5cdr", "500"): (0.8599, 0.8616, 0.8527),
    ("main", "bc5cdr", "1000"): (0.8802, 0.8802, 0.8762),
    ("main", "bc5cdr", "3000"): (0.8971, 0.8941, 0.8923),
    ("main", "bc5cdr", "ALL"): (0.9034, 0.9003, 0.8994),
    ("main", "ncbi", "500"): (0.8261, 0.8247, 0.8192),
    ("main", "ncbi", "ALL"): (0.8732, 0.8791, 0.8749),
    ("large", "bc5cdr", "ALL"): (0.9054, 0.9015, 0.9025),
}

failures = []


def check(label, passed):
    print(f"  [{'ok' if passed else 'FAIL'}] {label}")
    if not passed:
        failures.append(label)


def f1_from_counts(c):
    denominator = 2 * c["TP"] + c["FP"] + c["FN"]
    return 2 * c["TP"] / denominator if denominator else 0.0


runs = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "run_records").glob("*.json"))]

print("Files")
check(f"{len(runs)} run records (expected 249)", len(runs) == 249)
with open(ROOT / "manifest_all_runs.csv", newline="", encoding="utf-8") as f:
    manifest = {(row["arm"], row["run"]): row["cfg_hash"] for row in csv.DictReader(f)}
check("manifest and run records list the same runs and configuration hashes",
      manifest == {(r["arm"], r["run"]): r["cfg_hash"] for r in runs})
check("released notebook matches the SHA-256 hash printed in the paper",
      NOTEBOOK.exists() and hashlib.sha256(NOTEBOOK.read_bytes()).hexdigest() == NOTEBOOK_SHA256)

print("\nScores")
tested = [r for r in runs if "test_f1" in r]
check(f"test F1 of {len(tested)} runs follows from their TP, FP, and FN counts",
      all(abs(f1_from_counts(r["per_class"]["all"]) - r["test_f1"]) < 1e-9 for r in tested))
check("no test score is stored for the learning-rate sweep",
      not any("test_f1" in r for r in runs if r["arm"] == "lr_sweep"))
quantized = {"microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract": 72,
             "microsoft/BiomedNLP-BiomedBERT-large-uncased-abstract": 144}
check("every QLoRA run has all target layers in 4 bits",
      all(r["quantized_layers"] == quantized[r["model_id"]] for r in runs if r["method"] == "QLoRA"))

print("\nSentence subsets")
# file, number of sentences to draw from, offset added to the run seed
SUBSET_FILES = (
    ("bc5cdr_train_indices.json", 5228, 0),
    ("ncbi_train_indices.json", 5433, 0),
    ("bc5cdr_small_validation_indices.json", 5330, 1),
)
for name, population, offset in SUBSET_FILES:
    subsets = json.loads((ROOT / "subset_indices" / name).read_text(encoding="utf-8"))
    same = True
    for key, stored in subsets.items():  # keys look like seed42_N500 or seed42_val500
        seed = int(key.split("_")[0][len("seed"):])
        order = list(range(population))
        random.Random(seed + offset).shuffle(order)
        same = same and sorted(order[:len(stored)]) == stored
    check(f"{name}: all {len(subsets)} lists can be redrawn from their seeds", same)

print("\nMean test F1 over five seeds")
print(f"  {'protocol':<14}{'corpus':<8}{'N':<6}{'Full FT':>16}{'LoRA':>16}{'QLoRA':>16}")
all_match = True
for (arm, dataset, size), printed in PAPER_F1.items():
    cells = []
    for method, expected in zip(METHODS, printed):
        scores = {r["seed"]: r["test_f1"] for r in runs
                  if (r["arm"], r["dataset"], r["size"], r["method"]) == (arm, dataset, size, method)
                  and (arm != "large" or abs(r["lr"] - LARGE_RATE[method]) < 1e-9)}
        all_match = all_match and set(scores) == set(SEEDS) and round(mean(scores.values()), 4) == expected
        cells.append(f"{mean(scores.values()):.4f} ± {stdev(scores.values()):.4f}")
    name = {"orig": "fixed budget", "main": "step-matched", "large": "large model"}[arm]
    print(f"  {name:<14}{dataset:<8}{size:<6}" + "".join(f"{c:>16}" for c in cells))
check("all 27 means equal the values in the paper", all_match)

print(f"\n{len(failures)} check(s) failed." if failures else "\nAll checks passed.")
sys.exit(1 if failures else 0)
