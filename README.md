# What carries over from English to Bangla?

Code for the paper **"What carries over from English to Bangla? Reading, hiding and erasing idiom meaning in
language model representations"** by Syed Rifat Raiyan and Yousuf Ibne Kamal Niloy.

The paper derives directions that separate kinds of meaning from English expressions, in six frozen encoders, and
asks what they read and what their removal takes away from Bangla idioms.

## Data

The summary results behind the paper are in [`paper_results/`](paper_results/).
The corpus itself is not included. It is the public Bagdhara collection (CC BY-SA 4.0):

```bash
python run_research.py download-data --out outputs/download
```

The paper uses the export dated 1 March 2026 (10,359 records). A later export may give different numbers.

## Run

```bash
pip install -r requirements.txt
bash reproduce.sh path/to/bagdhara_export.json
```

One NVIDIA GPU is needed (we used an RTX 3090, 24 GB). Model and sentence-encoder revisions are pinned in
`configs/full_3090.json`; the translation model (`facebook/nllb-200-distilled-600M`) is not pinned. The full run
takes many hours and downloads several gigabytes of model weights. A stopped run resumes from its checkpoints.

## Where each result comes from

These are the places a new run writes to; the published copies are in `paper_results/`. Paths starting with `primary/`
are under the output folder (`outputs/` by default).

| In the paper | File | Written by |
|---|---|---|
| Table 3, the 12 classes | `followup/results_followup/label_audit.json` | `run_followup.py` |
| Table 4 and S1 Fig A, chosen layers | `layer_selection.json` (in `primary/` and `followup/results_followup/`) | steps 2 and 3 |
| Table 5, Fig 4, S1 Table B: the idiom alone | `results/X16_idiom_prospective/` | X16 |
| Table 6, S1 Table F: word and character counts | `primary/**/bow_baselines.csv`, `results/X13_idiom_isolated/`, `results/X4_pooling_matched/` | step 2, X13, X4 |
| Table 7, Fig 5, S1 Table G: masking | `results/X4_pooling_matched/` | X4 |
| Table 8, Fig 6, S1 Table A: erasure | `followup/results_followup/scores.csv`, `hypotheses.csv` | `run_followup.py` |
| Table 9, S1 Tables H and I: other erasers | `results/X9_erasers_nonlinear/summary.csv` | X9 |
| S1 Table C: classifier-weight directions on sentences | `results/X5_balanced_metrics/tests.csv` | X5 |
| S1 Table D: other groupings | `results/X2_concepts/`, `results/X11_taxonomy_robustness/` | X2, X11 |
| S1 Table E: tuned penalty | `followup/results_followup/validation_selected_mlr.csv` | `validation_selected_mlr.py` |
| S1 Fig B: penalty path | `results/X12_penalty_path/path.csv` | X12 |

In Table 8 the accuracy with nothing removed equals the accuracy after the English-fitted eraser (`scores.csv`)
plus `english_effect` (`hypotheses.csv`).

Not scripted here: the figures, the worked example of Fig 3, the hand-picked examples of S1 Table K, and the
per-class summary of S1 Table L (its numbers by model are in `paper_results/per_class/`). The manual check of the
classes (S1 Table J) is not part of this repository. The names `X2` to `X16` are only internal labels of the analyses.

## Layout

```
idiom_subspace/   data splits, classes, hidden states, estimators, probes, erasers
followup/         second division: the plan written in advance and its tests
experiments*/     the analyses run by run_experiments.py
configs/          settings of the real runs
```

`followup/FOLLOWUP_PLAN.md` and `experiments3/PLAN_X16.json` are the plans as written before those runs. They cover
some questions that are not part of the paper.

## Status of this code

This folder is a trimmed copy of the research code. The files listed in `UNCHANGED_FILES.sha256` are identical,
apart from line endings, to the research files (`sha256sum -c UNCHANGED_FILES.sha256`). The others differ only in
folder paths, had unused tools removed, or are the short entry scripts written for this release. **The trimmed folder has not been re-run
from start to finish.** What was checked on the trimmed folder, without a GPU or model weights:

- all modules import and the frozen plan of `experiments3` is unchanged;
- the second division of the real data is rebuilt exactly (its split report matches the saved one);
- the sentiment word-count baselines of the first division, run with scikit-learn 1.4.2 instead of 1.7.2,
  are within 0.8 accuracy points of the saved values, not identical.

## License

The code is released under the MIT License (see `LICENSE`). The license does not cover the Bagdhara corpus or text
taken from it (CC BY-SA 4.0, see `paper_results/README.md`), or the pretrained models, which have their own terms.
