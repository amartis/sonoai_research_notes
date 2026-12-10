---
id: DEC-190
title: Epic 1 value case - six claims with reference lines, three stages
status: accepted
area: [training, datasets]
created: 2026-12-09
from: [DIS-109]
related: [DEC-065, DEC-076, DEC-150, DEC-176, DEC-170, DEC-179, EXP-005]
superseded_by:
---
# DEC-190: Epic 1 value case - six claims with reference lines, three stages

**Status: accepted** by the user on 2026-12-10 ("I approve all"), with rule 8 (the audience is
buyers and partners). Drafted by a research assistant session (`/assist`, scope: epic 1) on
2026-12-09, after the user's remark that a benchmark has to prove the value of the model. The same
message asked for the statements that need no additional labeling, with the code that computes them
kept in the repo. The kidney outline test set of rule 5 is Open Kidney, which waits for the user's
registration.

## Context

Epic 1 (upper-abdomen anatomy segmentation: liver, kidney, stomach, gallbladder; mission [DEC-065](DEC-065-mission-upper-abdomen-anatomy-segmentation.md))
has six trained recipes; the results are in [EXP-005](../experiments/EXP-005-epic1-six-recipes-seed0.md) (six recipes at seed 0). A score on one more
test set does not show what the model is worth. [DIS-109](../discussions/DIS-109-epic1-value-case-prove-value-of-anatomy-model-with-numbers.md) (epic 1 value case, the discussion behind
this record) collected what does: a number beside a reference line that a reader already trusts.
Its facts F1 to F12 are cited below by number with a few words each. Two of them changed the first
plan: all 735 images of AUL (public liver set) are exact copies of images in dataset 261023, 567 of
them in the epic 1 train split (fact F2 of DIS-109, AUL is inside our training data); and the
labeler's own repeat outlines give a human line of Dice 0.895 for the liver and 0.889 for the kidney
(fact F6 of DIS-109, a human reference from our own labels), beside 0.907 and 0.910 for recipe R4
(DINOv3 ConvNeXt-B encoder, MLP decoder) on the test split.

## Decision

1. **The value case is an independent report with no bar.** It does not change the bar of DEC-065
   or the pass rule of [DEC-076](DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md) (epic 1 metrics), and no public set shapes a split, a metric or a
   checkpoint choice, as rule 1 (independent report) of [DEC-150](DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md) (epic 7 benchmark) says for epic 7.
2. **Six claims, each a number beside a reference line.**

   | Claim | Our number | Reference line |
   |---|---|---|
   | Holds on datasource groups never seen | Test Dice per organ with 95% confidence interval, the worst group, the result without near-linked groups | Published results of models trained on the tested set, quoted as reported |
   | As good as a human reader | Model against labeler, per organ | Labeler against own repeat (Table 1 of DIS-109); labeler against the public outlines of AUL on the shared images; the two readers of Open Kidney (public kidney set) |
   | At the level a cleared product showed | Organ detection accuracy, sensitivity and specificity per organ; Dice per organ | 0.80 for each, the acceptance levels in the 510(k) summary K253366 (fact F8 of DIS-109, what a cleared product showed) |
   | Better than the alternatives on the same images | R4 minus R1 (TransUNet) with a paired 95% confidence interval | Later: open-weight models on our test split |
   | Works on public data it never saw | Kidney outline Dice; organ detection on public organ-class sets | The reader pair and the trained models of that set |
   | Saves work | Share of model outlines a reader accepts unchanged; long-axis agreement from outlines | 42.4% accepted unchanged for earlier drafts (fact F10 of DIS-109, work saved); the kidney length result of K231966 |

   *Table 1. The six value claims of epic 1. Every number from another data set is context: it is
   quoted with its data set, n and protocol, and the report never calls our model better than a
   model that was tested on other images.*
3. **Stage A uses what exists: no training, no new inference, no labeler time.** From the per-sample
   records of EXP-005: organ detection sensitivity, specificity and accuracy per organ, the paired
   difference between R4 and R1, and every result with and without the test groups that have
   near-duplicate links to train or val. From the label tables: the repeat Dice of Table 1 of
   DIS-109 as a kept record, and the labeler's liver outlines against AUL's public outlines on the
   shared images.
4. **AUL is not a test set for epic 1.** No epic 1 result on AUL, or on the AUL test split of
   UltraBench 2 (public benchmark of encoders on ultrasound tasks), is reported as unseen data. AUL
   serves as a second-reader line for the liver only.
5. **A public test set has zero exact copies in 261023 and is sealed for epic 1.** It enters no
   training, selection, threshold or tuning step of epic 1; it is scored once with the checkpoints
   already selected on val; R4 is the primary model and R1, R5, R6 are secondary, declared before
   scoring. The exact image match against all of 261023 comes first; near matches are reported in a
   second row. Images go through the training input pipeline, every exclusion is counted, and an
   organ a set does not label is unknown and unscored. Candidates (fact F3 of DIS-109, public copies
   in the epic 1 splits): URI-CAD for the kidney outline, the Dhaka abdominal organ set, UIdataGB
   and the kidney stone set for organ detection, Open Kidney once downloaded and matched. **Which of
   them are used is the user's choice** (open question 2 of DIS-109: URI-CAD is the sealed external
   test set of epic 10, kidney findings).
6. **Stage C waits for the stage A result:** a planned second read with accept-or-edit verdicts and
   time; open-weight models, each scored only on sets it has not seen and with no prompt taken from
   the reference outline (rule 4 of [DEC-176](DEC-176-epic9-benchmark.md), epic 9 benchmark); the fine-tuning protocol of
   UltraBench 2, without the AUL tasks.
7. **Weak points go in the same table as the strong ones:** W2 for the liver (share of liver-absent
   samples with no liver drawn, 0.584), the unknown origin of the 11 test groups, the near-duplicate
   links, and the small n of each human line.
8. **The audience is buyers and partners** (the user, 2026-12-10). For buyers the claims "as good
   as a human reader", "at the level a cleared product showed" and "saves work" lead. For partners
   the report adds what the claim examples of DIS-109 (its addendum of 2026-12-10, how others state
   such claims) show they ask for: runtime per image and model size, the long axis of the kidney
   outline within a stated percent of the reader's (the form of the 510(k) summary K253595), and
   false positive and false negative rates of organ detection against levels set in advance. A
   planned second read uses three readers, as the clearance summaries do.

## Consequences

- The first value table needs only the run folders of EXP-005 and table reads.
- A kidney or organ detection result on public data needs new code (a reader for public sets and an
  evaluation entry point) and the user's choice of sets; it writes one new table per set under
  `derived/`, asked for when its task starts.
- A statement such as "trained on private clinical data only" is not true for epic 1: 14.2% of its
  train samples are exact copies of public images.
- The liver false positive rate (41.6% of liver-absent test samples) is far above the levels
  others state for anatomy recognition (under 5%), so the liver-negative audit and re-read of
  [DIS-049](../discussions/DIS-049-epic1-low-test-w2-liver-label-check.md) (low test W2 liver) decide whether an organ recognition claim can be made.
- The human lines are small (6 to 36 repeat pairs inside one labeling project). A claim "at human
  level" for an outside reader needs the planned second read of stage C.
- Other epics that test on public liver sets can reuse the catalog check that found the AUL copies;
  this record changes nothing for them.
