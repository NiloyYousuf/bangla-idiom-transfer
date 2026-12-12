#!/usr/bin/env bash
# Reproduce every computed number in the paper. Needs one NVIDIA GPU (we used an RTX 3090, 24 GB).
#   bash reproduce.sh path/to/bagdhara_export.json
set -euo pipefail

DATA="${1:?usage: bash reproduce.sh path/to/bagdhara_export.json}"
RUN="${RUN:-outputs}"                        # all caches and intermediate files go here
FOLLOWUP="$RUN/paper_followup_seed1_20261021"
CONFIG=configs/full_3090.json

mkdir -p "$RUN/configs" "$RUN/inputs"
cp "$CONFIG" "$RUN/configs/"
cp "$DATA" "$RUN/inputs/bagdhara_export_done_2026-03-01_010356.json"

# 1. Machine-translated literal meanings (part of the label and input files)
python run_research.py translate-literals --config "$CONFIG" --data "$DATA" --out "$RUN/literals"

# 2. First division: splits, classes, hidden states, layer choice, word-count baselines
python launch_gpu_jobs.py --config "$CONFIG" --data "$DATA" --out "$RUN/primary" --gpus 0 \
    --probe-backend torch --literal-reviews "$RUN/literals/literal_glosses_mt.csv"

# 3. Second division: the tests written down in advance, and the tuned classifier-weight check
python followup/run_followup.py --campaign "$RUN" --out "$FOLLOWUP"
python followup/validation_selected_mlr.py --followup "$FOLLOWUP"

# 4. The remaining analyses
for X in X5 X2 X4 X13 X9 X11 X12 X16; do
    python run_experiments.py "$X" --campaign "$RUN" --out "$RUN/experiments"
done
