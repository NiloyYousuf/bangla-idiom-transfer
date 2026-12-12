"""Run one of the paper's analyses on a finished campaign.

    python run_experiments.py X16 --campaign outputs --out outputs/experiments

The campaign folder holds the output of the first two steps in reproduce.sh. Aggregate tables are written to
results/<experiment>/; checkpoints and item-level files go to --out. A stopped run resumes from its checkpoints.
"""
from __future__ import annotations

import argparse
import importlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# code: (module, results folder, data divisions: 0 = first, 1 = second)
EXPERIMENTS = {
    "X5": ("experiments.x5_balanced", "X5_balanced_metrics", [0, 1]),
    "X2": ("experiments.x2_concepts", "X2_concepts", [0]),
    "X4": ("experiments.x4_pooling", "X4_pooling_matched", [0]),
    "X13": ("experiments2.x13_idiom_isolated", "X13_idiom_isolated", [0]),
    "X9": ("experiments2.x9_erasers", "X9_erasers_nonlinear", [0]),
    "X11": ("experiments2.x11_taxonomy", "X11_taxonomy_robustness", [0]),
    "X12": ("experiments2.x12_penalty_path", "X12_penalty_path", [0, 1]),
    "X16": ("experiments3.x16_idiom_prospective", "X16_idiom_prospective", [1]),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("experiment", choices=list(EXPERIMENTS))
    parser.add_argument("--campaign", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--threads", type=int, default=8)
    args = parser.parse_args()

    import torch
    from threadpoolctl import threadpool_limits
    from experiments.common import Context, FOLLOWUP_NAME, base_config, configured_models

    if not torch.cuda.is_available():
        parser.error("a CUDA GPU is required")
    module, folder, splits = EXPERIMENTS[args.experiment]
    campaign = args.campaign.resolve()
    cfg = base_config(campaign)
    context = Context(experiment=folder, campaign=campaign, out=args.out.resolve(),
                      followup=campaign / FOLLOWUP_NAME, results=ROOT / "results",
                      models=configured_models(cfg), splits=splits, cfg=cfg, options={})
    torch.set_num_threads(args.threads)
    with threadpool_limits(limits=args.threads):
        importlib.import_module(module).run(context)


if __name__ == "__main__":
    main()
