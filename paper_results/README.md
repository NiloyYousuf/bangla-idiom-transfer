# Results behind the paper

The summary results of the runs reported in the paper. There are no model weights, hidden states, per-record
predictions or corpus export here.

| Folder or file | Used in the paper for |
|---|---|
| `followup/` | Tables 3, 4 and 8, Fig 6, S1 Fig A, S1 Tables A and E |
| `X16_idiom_prospective/` | Table 5, Fig 4, S1 Table B |
| `word_counts/`, `X13_idiom_isolated/`, `X4_pooling_matched/` | Table 6, S1 Table F |
| `X4_pooling_matched/` | Table 7, Fig 5, S1 Table G |
| `erasure/erasure_accuracy.csv` | accuracies of Table 8 and Fig 6 |
| `X9_erasers_nonlinear/` | Table 9, S1 Tables H and I |
| `X5_balanced_metrics/` | S1 Table C |
| `X2_concepts/`, `X11_taxonomy_robustness/` | S1 Table D |
| `X12_penalty_path/` | S1 Fig B |
| `per_class/` | S1 Table L: mean and standard deviation over the six models of the rows with `concept` F |
| `models/` | Table 4 and S1 Table M |

`split` 0 is the first division of the data and `split` 1 the second. `X2` to `X16` are internal labels of the
analyses. Some files also hold questions that are not part of the paper.

## Changes to the files

The files are as the runs wrote them, with two exceptions. Server folder paths were replaced by `<campaign>`. Word
vocabularies and lists of example expressions were removed from `followup/label_audit.json` and
`followup/split_audit.json`; each names what was removed under `removed_for_release`.

## License

The Bangla words in the two `label_report_split0.json` files come from the Bagdhara collection (Sakhawat et al., 2026,
[kaggle.com/datasets/sakhadib/bangla-bagdhara](https://www.kaggle.com/datasets/sakhadib/bangla-bagdhara)), licensed
CC BY-SA 4.0, and are shared under that license, not under the MIT license of the code.
