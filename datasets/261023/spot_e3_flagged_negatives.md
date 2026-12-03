# Epic 3 review list on 261023: train negatives that all four runs flag ([TASK-396](../../../backlog/tasks/task-396%20-%20Epic-3-reader-review-of-the-train-negatives-that-all-four-runs-flag-Label-Studio-project-of-kind-spot_review-on-machine01-host-pull-the-result-dataset-record.md))

TASK-396 (reader review of the train negatives that all four epic 3 runs flag), from [DIS-094](../../discussions/DIS-094-epic3-runs-r1-r4-what-the-scores-show-and-how-to-improve.md) (discussion:
what the scores of the epic 3 runs R1 to R4 show and how to improve).

**Status: review list written on 2026-12-03 on `261023_plain` (plain style for local research), with the
user's ok. Not reviewed by a reader yet; no result table yet.** Aggregates only.

**Terms used.** *Datasource group* = datasources joined because an image occurs under both. *Sample* = one
crop of the epic 3 sample file version 1. *Any-spot score* = the image-level score of [DEC-112](../../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md) (epic 3
metrics) rule 1 for "any of the four spot classes" (hepatoma, hemangioma, hepatic cyst, hepatic stone).
*R1 to R4* = the four epic 3 runs of 2026-12-02 (stretch and fit-scale resize, seeds 0 and 1), the
numbering of the analysis note.

## Summary

1. **190 train samples that are negative for all four spot classes keep an any-spot score of 0.5 or more
   in all four runs at epoch 20** (1.9% of the 9,821 such negatives), although every labelled train
   lesion is fitted by then. The leading class is hepatic stone for 152 of them, hepatoma for 17, hepatic
   cyst for 16 and hemangioma for 5; it is the same class in all four runs for 90%. Train has 184
   labelled stones.
2. **They are unlabelled lesions or look-alikes; the list cannot say which.** A reader's check decides.
3. **The list has 250 rows:** the 190 flagged samples and 60 controls, in a shuffled order.

## Method

**Tables** (dataset 261023, plain style through `sonoai.paths.dataset_dir`; approved by the user on
2026-12-02 for reading and on 2026-12-03 for the new table): read
`derived/spot_e3_samples_v1_261023_plain_df.pkl` (the epic 3 sample file); written
`derived/spot_e3_flagged_negatives_v1_261023_plain_df.pkl` (the review list, never overwritten). The
per-sample records of the train evaluation at epoch 20 come from the four run folders.

Command (without `--write` it prints counts only):

```bash
python scripts/analysis/epic3_r1_r4/review_list.py --write
```

| Role (not shown to the reader) | Rule | Rows | Datasource groups |
|---|---|---|---|
| flagged | train; negative for all four spot classes; any-spot score at least 0.5 in all four runs | 190 | 17 |
| control negative | train; negative for all four; any-spot score under 0.05 in all four runs; drawn at random (seed 0) with the group shares of the flagged rows | 30 | 8 |
| control positive | train; hepatic stone positive with an outline; drawn at random (seed 0) | 30 | 10 |

Table 1. The three roles of the review list. The control negatives show how often a reader finds a lesion
in an image that no run flags; the control positives show whether the reader finds the labelled stones.

- Part of the negatives among the 190 flagged rows: other diffuse disease 135, none 44, not known 8,
  cirrhosis 3.
- Columns: the review order, the sample number, the role, the split, the datasource group, the image hash
  and crop box, the taskcrops ids, the state of each spot class, the part of the negatives, the leading
  class and whether it is the same in all runs, and per run the any-spot score, the stone score, the
  hepatoma score and the predicted spot area as a share of the image.
- Train only. Validation and test samples are not on the list: picking them for a label review by model
  error would bias those sets.

## Review project

Project definition `configs/labeling/projects/task-396-spot-e3-flagged-negatives.yaml`, project kind
`spot_review` (code repo, `docs/labeling.md`). A task shows one frame with the crop box of its listed
sample and one fixed instruction; it shows no score, role or current label. The reader picks findings
(hepatic stone, hepatoma, hemangioma, hepatic cyst, other lesion, look-alike, nothing there, cannot tell),
may draw a box around each lesion and may add a note. `sonoai-label pull` will write the result table
`derived/spot_e3_flagged_negatives_review_v1_261023_plain_df.pkl`.

Not done yet: the project in Label Studio (it runs on machine01-host only), the reading, the result.

## Limits

- The reader gets no hint where the model saw the spot; the spots are tiny (median 0.06% of the image).
  A reader may miss them as the first labelling did. Adding the model's location as a proposal box needs
  a prediction run with a checkpoint.
- The four runs share data, model and recipe; their agreement shows a systematic cause, not by itself a
  wrong label.
