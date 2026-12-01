---
id: DIS-048
title: A representative confusion matrix per run and epoch for the Epic 1 label-set targets
status: open
created: 2026-11-24
outcomes: [DEC-124, DEC-125, DEC-126]
related: [DEC-076, DEC-066, DEC-068, DEC-070, DEC-045, DEC-006, DEC-080, DEC-100, DEC-110, DEC-112, DEC-115]
---
# DIS-048: A representative confusion matrix for the Epic 1 label-set targets

**Read first (2026-11-30).** The user widened this discussion to epic 3 (spot liver diseases).
Layout: **rows are the ground truth (GT), columns are the prediction (PR)**; only plots (drawn
figures) show rows PR and columns GT. The section "Update 2026-11-30" at the end holds the current
definitions.

## Question

The user wants confusion matrices of the [TASK-197](../../backlog/tasks/task-197%20-%20Epic-1-runs-on-RunPod-R1-to-R6-at-seed-0-then-seeds-1-and-2-of-the-best-recipe-shift-test-EXP-record-with-the-DEC-076-verdict-per-recipe-DEC-080.md)
(Epic 1 runs R1 to R6 on RunPod) runs, per epoch, to get a feel for what the models confuse.
Two things make a plain confusion matrix ill-defined here: some pixels have no single true class
(the label set holds background and the unknown organs), and in many samples an organ has no
ground-truth pixels (closed negative or unknown). Few matrices per run and epoch are wanted; more
are accepted only if unavoidable.

## Facts checked

- Target ([DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md) rule 3): each
  pixel has a **label set** S. Inside one positive organ's polygon S = {that organ}; inside two or
  more overlapping polygons S = those organs; outside every polygon S = {background} plus the
  organs unknown in that sample; [target fill](../../docs/glossary/global-glossary.md) outside the
  crop is {background} ([DEC-068](../decisions/DEC-068-us-mild-v2-zero-image-and-background-outside-the-crop.md));
  ignore pixels (255) count nowhere. The prediction is one class (argmax of 5).
- What the runs keep ([DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md) rule 6.1):
  per sample, per epoch, per split, only 5 numbers per organ: presence state, predicted pixels P,
  polygon pixels G, overlap P∩G, input area. Not the joint counts (which class the missed pixels
  went to, or where the spilled predictions landed). So a full confusion matrix **cannot be built
  from the existing records**; it needs a new per-sample record.
- Checkpoints: the four fetched seed-0 run folders (R1, R4, R5, R6) hold `best.pt` only
  (checked by listing `checkpoints/`). Per-epoch matrices for these runs can therefore not be
  recovered later; only the selected epoch can be re-evaluated. R2 and R3 are not on machine01.
- Size of the problem (R4 seed 0, records of the first epoch; states do not depend on the epoch):

| Split | Samples | With ≥ 1 unknown organ | Positive: liver / kidney / stomach / gallbladder | Median polygon share of the input area, where positive |
|---|---|---|---|---|
| val | 3,007 | 983 (33%) | 2,288 / 1,486 / 539 / 316 | 11.3% / 6.6% / 1.8% / 2.5% |
| test | 2,168 | 503 (23%) | 1,617 / 1,063 / 367 / 268 | 15.0% / 10.7% / 2.5% / 2.2% |

Table 1. How common unknown organs and small organs are, R4 seed 0 evaluation records (aggregates
of the per-sample records; the states come from the targets). A third of val samples have
pixels with no single true class; liver polygons are about 5 times larger than gallbladder ones.

- Re-evaluating one checkpoint on val and test on machine01's CPU: about 9 to 16 min per run
  (derived from the TASK-197 note "11 reads of val and test take 1.7 to 2.9 h"; not measured).

## Reasoning

1. **Rows are kinds of label set, not classes.** A pixel has a true class only when its label
   set has one member. So the rows are: background only; liver; kidney; stomach; gallbladder;
   two or more organs (overlapping polygons); and **background or unknown organ** (outside the
   polygons, in a sample with an unknown organ). Columns are the 5 predicted classes. "VOID" is
   not used for the last row: it is a global term with another meaning ([DEC-043](../decisions/DEC-043-cirrhosis-task-gt-organ-layer-predicted-cirrhosis-only.md), the
   `lseg_cirrhosis_v4` organ layer).
2. **Average over samples, as W1 does.** A pixel-pooled matrix (sum all pixels, then normalise)
   is dominated by the liver and by large crops (Table 1); DEC-076 rule 3 rejected pixel pooling
   for selection for the same reason. A sample-mean matrix tells the same story as W1 and W2.
3. **Empty rows drop out per row ("zero area").** Normalise each row within each sample, then
   average row r only over the samples where row r has at least one pixel. A closed-negative or
   unknown organ adds nothing to its own row in that sample (no zero, no NaN). Each row then sums
   to 1, and its n (samples) is printed beside it. The diagonal of an organ row is then the mean
   share of the polygon that the model found (mean recall over positives).
4. **False positives need the second view.** In a row-normalised view, phantom predictions are a
   tiny share of the large background rows and look like 0. The column-normalised view (where do
   the pixels predicted as c lie?) shows them directly. In that view the "background or unknown
   organ" pixels split cleanly for each column c: c known absent or positive there (an error,
   the pixels W2 counts) versus c unknown there (not scored). Two views of the same counts.
5. **Epochs are curves, not 30 heatmaps.** Full matrices at the selected epoch; over epochs,
   curves of a few quantities. The existing records already give, per epoch and organ, the margins
   of the matrix: mean recall (P∩G / G), mean spill (share of predicted c outside c's polygon,
   1 − P∩G / P) and phantom rate (1 − W2). Which class takes the missed or spilled pixels needs
   the new record, so its per-epoch curves exist only for runs trained after the record is added.
6. **Test only at the selected epoch.** Per-epoch test matrices invite an informal choice on
   test ([DEC-045](../decisions/DEC-045-per-sample-confusion-matrices-in-runs.md) rule 3).

```
Recall view (rows sum to 1)            pred: bg    liver kidney stomach gb     n
  background only                           .97    .01   .01    .01    .00   2,990
  liver                                     .06    .92   .01    .01    .00   2,288
  kidney                                    ...                                1,486
  stomach / gallbladder / two or more organs ...
  ---------------------------------------------------------------
  background or unknown organ               .80    .05   .03    .10    .02     983
                                       (each organ cell also gives the part where that organ
                                        is known absent: an error)
```

Figure 1. Layout of the recall view (made-up numbers, layout only). The precision view has the
same rows and columns, normalised per column, with the last row split per column into "c known
absent" (error) and "c unknown" (not scored).

## Options considered

- **A: one recall-view matrix per run** at the selected epoch. Fewest figures; phantom
  predictions are nearly invisible.
- **B (recommended): recall view and precision view per run** at the selected epoch, val and
  test, plus margin curves over epochs on val. One figure per split (two panels) and one curve
  figure per run.
- **C: full matrices at every epoch** (30 per run and split). Only possible for runs trained
  with the new record; too many to read.
- Weighting: **sample-mean** (recommended, as W1) or **pixel-pooled** (better when the question
  is "where do most pixels go", e.g. for loss weighting).
- Data: **re-evaluate `best.pt`** of the six seed-0 runs on machine01 (no retraining; same code
  for all six) and **add the record to the trainer** so that the seed 1 and 2 runs of the best
  recipe get per-epoch matrices (recommended), or re-run seed 0 (cost of six RunPod runs).

## Conclusion

Pending the user's answers (see open questions).

## Open questions

1. Views: B (recall and precision views, plus margin curves)?
2. Weighting: sample-mean?
3. Data: re-evaluate `best.pt` of the six seed-0 runs on machine01, and add the record to the
   trainer before the seed 1 and 2 runs (which would then wait for that method task)?

## Update 2026-11-30: layout, six matrices, math (Epic 1 and epic 3)

Decided in [DEC-126](../decisions/DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md) (rows GT, plots transposed, six kinds;
it replaces [DEC-124](../decisions/DEC-124-confusion-matrix-layout-and-six-kinds.md), the first layout decision of the same day) and
[DEC-125](../decisions/DEC-125-per-sample-confusion-records-every-train-epoch.md) (per-sample
records, train every epoch). The user accepted these, and the five names below, on 2026-11-30.

### Names

Outcome: the user chose all five proposed names on 2026-11-30, as global terms.

| Axis | User's working word | Chosen name | Other name considered |
|---|---|---|---|
| What a pixel adds | discrete | pixel-count | hard |
| What a pixel adds | continuous | probability-sum | soft |
| Which pixels a GT row takes | sure | sole-class | certain-class |
| Which pixels a GT row takes | unsure | shared-class | uncertain-class |
| Which pixels a GT row takes | any | member-class | any-class |

Table 2. Names of the two axes. "soft confusion matrix" is already used by
[DEC-013](../decisions/DEC-013-shared-score-formulas-losses.md) (losses reuse the score formulas)
for a matrix whose targets may also be fractions. "any" is close to "any spot class", the epic 3
yes/no item over four classes.

Screen for a new global term ([DEC-073](../decisions/DEC-073-how-new-terms-are-coined.md), how new
terms are coined, point 1): the names recur (this record, DEC-126, per-sample records, reports);
no glossary term says them; the phrase, for example "matrix whose row c takes only pixels whose
label set is c alone", is long each time. Each replaces that phrase.

### Definitions

For one sample s:

- I is its set of pixels without the ignore value. C is the set of K classes (background included;
  K = 6 in epic 3, K = 5 in Epic 1).
- S_i, a non-empty subset of C, is the **label set** of pixel i: the classes the labels allow
  there. In epic 3 it is the target set after the stone rule
  ([DEC-110](../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md)
  rule 3: where a stone outline overlaps a mass outline the set is the stone alone).
- p_i(d) is the softmax probability of class d at pixel i; the p_i(d) sum to 1 over d.
- y_i = argmax over d of p_i(d) is the predicted class.
- [x] is 1 when x is true, else 0.

What pixel i adds to PR column d, a_i(d):

| Kind | a_i(d) |
|---|---|
| pixel-count | [y_i = d] |
| probability-sum | p_i(d) |

Table 3. The two ways a pixel is added.

Whether pixel i enters GT row c, b_i(c):

| Kind | b_i(c) | Reading |
|---|---|---|
| sole-class | [S_i = {c}] | the labels say the pixel is c |
| shared-class | [c in S_i and size of S_i >= 2] | c is allowed, and so is another class |
| member-class | [c in S_i] | c is allowed |

Table 4. The three row rules.

The six matrices, each K x K, with row c (GT) and column d (PR):

    M_s(a, b)[c, d] = sum over i in I of b_i(c) * a_i(d)

Identities:

1. member-class = sole-class + shared-class, cell by cell, for each way of adding.
2. The sum of row c over the columns is N_b(c) = sum over i of b_i(c), the number of pixels the
   row takes. It is the same for pixel-count and probability-sum.
3. The sole-class row sizes add up to the number of pixels with a one-class label set. The
   member-class row sizes add up to the sum of the label set sizes, which is at least the number
   of pixels: a pixel with k allowed classes is in k rows. The shared-class and member-class
   rows therefore overlap and must not be added up into pixel totals.

### The 0.5 threshold against argmax

The user's working rule for pixel-count was a_i(d) = [p_i(d) > 0.5]. With a softmax at most one
class can exceed 0.5, and that class is then the argmax. So the two rules differ only on pixels
where no class exceeds 0.5. The 0.5 rule counts those nowhere, so identity 2 fails. With K = 6,
probabilities such as 0.40, 0.35, 0.25, 0, 0, 0 are possible. Recommended: argmax, which
the predicted areas, Dice and stored records already use
([DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md), epic 3
metrics: a pixel is predicted as c when c is the argmax). If the 0.5 rule is wanted, it needs an
extra column "no class above 0.5" and a new record.

### Worked example

Classes background (bg), H and C; three pixels. Made-up numbers.

| Pixel | Label set | p(bg), p(H), p(C) | argmax |
|---|---|---|---|
| 1 | {H} | 0.10, 0.70, 0.20 | H |
| 2 | {bg, C} | 0.40, 0.25, 0.35 | bg (no class above 0.5) |
| 3 | {bg} | 0.80, 0.10, 0.10 | bg |

Table 5. Example input.

```
              pixel-count                      probability-sum
              PR bg    H     C                 PR bg    H     C
sole    GT bg    1     0     0                    0.80  0.10  0.10
        GT H     0     1     0                    0.10  0.70  0.20
        GT C     0     0     0                    0     0     0
shared  GT bg    1     0     0                    0.40  0.25  0.35
        GT H     0     0     0                    0     0     0
        GT C     1     0     0                    0.40  0.25  0.35
member  GT bg    2     0     0                    1.20  0.35  0.45
        GT H     0     1     0                    0.10  0.70  0.20
        GT C     1     0     0                    0.40  0.25  0.35
```

Figure 2. The six matrices of the three pixels of Table 5. Pixel 2 appears in two rows of the
shared-class matrix.

### What to store: one table per way of adding

All six matrices follow from two per-sample tables with one row per label set v:

    J_s(a)[v, d] = sum over i in I of [S_i = v] * a_i(d)
    M_s(a, b)[c, d] = sum over v of beta_b(v, c) * J_s(a)[v, d]

where beta_b(v, c) is b_i(c) for a pixel with S_i = v. J and M have the same layout: rows from the
ground truth (label sets in J, classes in M), columns the predicted classes.

- J(pixel-count) is already in the epic 3 per-sample record ([TASK-286](../../backlog/tasks/task-286%20-%20Epic-3-evaluation-for-seg_spot_v1-top-50-image-score-pixel-scores-with-the-stone-counted-for-its-mass-per-sample-record-validation-AUC-and-Dice-measures-synthetic-tests-DEC-112.md), epic 3 evaluation). Its
  rows use the sets **before** the stone rule. The set after the rule follows from them: a set that
  holds the stone and a mass but not background can only be a stone-mass overlap, so it is read as
  the stone alone. All three pixel-count matrices need no new data.
- J(probability-sum) is **not stored**. It cannot be computed later without running a checkpoint
  again, and only the kept checkpoints have weights. It must be added before the first full run.
- Epic 1 records hold neither table (see "Facts checked").

### Reading the matrices

- **Row-normalised** (each GT row sums to 1): M[c, d] / N_b(c). On the sole-class pixel-count
  matrix the diagonal is the share of class c's sole-class pixels predicted as c (recall on those
  pixels). Sample mean: normalise within each sample, then average row c over the samples with
  N_b(c) > 0, and print that n beside the row.
- **Column-normalised** (each PR column sums to 1): meaningful for the sole-class matrix only,
  because only its rows do not overlap. It leaves out every shared-class pixel, so a false
  prediction there is not seen and the precision it suggests is too high.
- **Certainly wrong predictions** are in none of the six matrices as one number: pixels predicted
  d whose label set does not hold d,
  E(d) = sum over v without d of J(pixel-count)[v, d]. E(d) divided by all pixels predicted d is
  the share of PR column d that the labels rule out. It counts shared-class pixels once.
- The background sole-class row holds pixels outside every outline of samples where every other
  class is known absent, and the target fill (for example the padding of the fit-scale resize
  mode), which can raise its diagonal in pooled matrices.

### Which are useful (analyst's judgement, not tested on runs)

| Priority | Matrix or view | Use |
|---|---|---|
| 1 | sole-class pixel-count, row-normalised, sample mean | main view: where the pixels of class c go |
| 2 | certainly wrong share E(d) per PR column | false predictions, shared-class pixels included |
| 3 | sole-class probability-sum, row-normalised, sample mean | change over epochs before the argmax flips, most likely for small or rare classes such as the stone |
| 4 | sole-class pixel-count, pooled counts and column-normalised | where most pixels are; precision on sole-class pixels only |
| low | shared-class (both) | diagnostic; an off-diagonal cell is not necessarily an error |
| low | member-class (both) | the sum of two different things; hard to read |

Table 6. Suggested use of each view.

### Time to evaluate train at every epoch

[DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3
model and training) rule 6.2 evaluates the unaugmented train split every 5 epochs.

| Measure | Value | Basis |
|---|---|---|
| Epic 1 run R5, 224 px, one A100: training steps per epoch, 14,836 samples | 142 s | measured, run log, median of 30 epochs |
| Same run: train evaluation, 14,836 samples | 69 s | measured, run log, median of 6 evaluations |
| Epic 3 spot scoring per 512 px sample, CPU, as coded | 31.1 ms | measured on machine01, synthetic input, median of 15 |
| Added probability sums per sample, CPU | 3.8 ms | the same; a trial implementation |
| One train evaluation, 11,329 samples, with the sums | 6.6 to 11 min | estimate: lower end scoring only; upper end adds the Epic 1 time per sample scaled by pixel count |
| 16 more train evaluations in a 20-epoch run | 1.8 to 3.0 h, about $4 to $7 at $2.19/h | estimate |
| Record size per sample, now and with the sums | 1.6 and 3.0 kB | measured on one synthetic record |
| Records of one run: as planned now; with sums and train every epoch | about 0.23 GB; 0.98 GB | computed from the sizes |

Table 7. Cost of train records at every epoch. The RunPod CPU speed and the 512 px GPU time are
not measured.

DEC-115 estimates about 4.2 h and $9 per run. The extra time is 43% to 71% of that. The spot
scoring runs sample by sample on the CPU while the GPU waits; validation and test alone (4,847
samples) take about 2.8 min of scoring per epoch with the sums, so the DEC-115 estimate may be low.
Moving the counting to the GPU may remove most of the scoring time (not measured). The one-epoch
timing run ([TASK-294](../../backlog/tasks/task-294%20-%20Epic-3-one-epoch-timing-run-on-RunPod-peak-memory-at-micro-batch-32-in-bf16-step-time-minutes-per-epoch-and-cost-of-the-stretch-recipe-DEC-115-rule-7.md))
can measure the real train evaluation time. Counting during the training steps is not a
substitute: train samples are augmented, drawn with replacement, and scored by changing weights.

### Answers (2026-11-30)

| Question | The user's answer |
|---|---|
| Pixel-count by argmax or by the 0.5 threshold? | argmax; a stone-mass overlap read as the stone alone. The layout first chosen (DEC-124) was changed the same day, next row |
| Layout (the user's later message the same day) | rows GT and columns PR everywhere; rows PR and columns GT only when plotting (DEC-126) |
| The five names of Table 2? | accepted |
| Train at every epoch? | the DEC-125 plan: record the probability sums, make the scoring faster, add the matrices to the report, measure, then decide from the time |

Table 8. Answers that settle the layout, names and records.

Still open: the Epic 1 data question (open question 3 of the 2026-11-24 list above: re-evaluate the
selected checkpoints of the Epic 1 runs and add the record to the trainer). The views and weighting
of its questions 1 and 2 are not decided; Table 6 is the analyst's suggestion. The discussion stays
open for these.
