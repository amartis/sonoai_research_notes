---
id: DEC-201
title: Epic 10 dataset preparation and splitting - three folds over whole datasource groups by a seeded search, the copy of Open Kidney held out of all training, the largest stone group in the folds, 261023 only in the baseline and the public stone set as one comparison run
status: accepted
area: [datasets, training]
created: 2026-12-10
from: [DIS-114]
related: [DEC-170, DEC-192, DEC-194, DEC-196, DEC-174, DEC-200, DEC-108, DEC-175, DEC-193, DEC-024]
superseded_by:
---
# DEC-201: Epic 10 - dataset preparation: three folds, the copy of Open Kidney held out, public sets

**Status: accepted** by the user on 2026-12-11 ("ok", as written). Drafted in a research assistant session (`/assist`, theory mode) on 2026-12-10
for [TASK-424](../../backlog/tasks/task-424%20-%20Decide-epic-10-dataset-preparation-and-splitting-public-sets-admitted-for-training-folds-over-whole-datasource-groups-the-largest-stone-group-open-and-closed-negatives-where-a-mixed-pool-is-stored-DEC-170.md)
(decide dataset preparation and splitting of epic 10, kidney disease ultrasound diagnosis). The
discussion is [DIS-114](../discussions/DIS-114-epic10-task-definition-and-dataset-preparation-topics.md)
(epic 10 task definition and dataset preparation topics); its Table 1 holds the facts cited here as
D1 to D10. Lines marked "Assumption" go beyond the records.

**Amended on 2026-12-11** by two later decisions of the user: rule 15 of [DEC-203](DEC-203-epic10-metrics-auc-over-folds-group-interval-verdict.md) (epic 10 metrics)
replaces how rule 9 judges the comparison run with the public kidney stone set (on the validation
splits, by the validation AUC); rule 6 of [DEC-205](DEC-205-epic10-optimisation-recipe-rounds-seeds.md) (epic 10 optimisation) adds to rule 5 that the
largest stone group is never a validation group.
**Amended on 2026-12-11** by the user, in [TASK-505](../../backlog/tasks/task-505%20-%20Epic-10-sample-table-and-three-folds-origin-check-of-the-two-stone-heavy-groups-kept-kidney-crops-with-a-state-per-finding-the-copy-of-Open-Kidney-held-out-seeded-fold-search-dataset-record-DEC-201.md) (epic 10 sample table): the validation split of rule 5 is found by the smallest largest gap between each finding's share of positives and the share of samples, not by the search of rule 4, because that search left fold 2's training side with 57 of its 245 stone positives; see the dataset record [kidney_e10_sample_table](../datasets/261023/kidney_e10_sample_table.md).

## Context

The mission ([DEC-170](DEC-170-epic10-mission-kidney-findings-on-ultrasound.md), the epic 10 mission,
accepted 2026-12-04) fixes the frame: training on the kidney samples of 261023 and on public sets
admitted one by one (rule 4), a fingerprint match first (rule 5), a sealed external test set (rule 6),
and folds over whole datasource groups so that every group with findings is tested once (rule 7).
[DEC-192](DEC-192-epic10-absent-and-contested-answers-relabeling-list.md) (absent and contested
answers) and [DEC-196](DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md) (a skipped
task leaves out that finding only) fix which crops stay and what each finding's state is. Left were
the number of folds, the largest stone group, the validation split, the public sets, and one new
fact: a whole datasource group of 261023 is a copy of Open Kidney (the public kidney outline set),
which [DEC-194](DEC-194-epic10-open-kidney-sealed-test-set-not-training.md) (Open Kidney is a sealed
test set, accepted 2026-12-10) had sealed before the match was known (fact D5 of DIS-114).

## Decision

1. **The samples** are the kidney crops kept by DEC-192 and DEC-196: 10,521 crops, each with a state
   per finding (positive, closed negative, unknown; fact D1). Training and scoring both use closed
   negatives only; an unknown state is masked (rule 3 of
   [DEC-200](DEC-200-epic10-task-definition-image-heads-outline-channels-kidney-target.md), epic 10
   task definition). The six crops that are negative for all five findings and have no
   kidney outline are left out: the mission is about images that show a kidney. Assumption: this
   session's choice.
2. **The copy of Open Kidney is held out of all training.** The datasource group of 261023 whose 494
   images are exact copies of Open Kidney images (group 7 of the
   [public kidney match](../datasets/261023/kidney_e10_public_match.md), record of [TASK-420](../../backlog/tasks/task-420%20-%20Epic-10-fingerprint-match-kidney-images-of-261023-against-the-public-kidney-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-DEC-170-rule-5.md)) is in no
   training split and no validation split of any fold, and in no data a pretrained start of epic 10
   was trained on. Then:
   - Open Kidney stays a test set of the kidney outline for epic 10 with all 514 distinct images,
     scored against its two sonographers (point 2 of DEC-194). Point 4 of DEC-194 ("a shared image is
     reported and left out of the score") is read as: an image shared with training data. This
     decision amends that point.
   - The group is also tested for the five findings against its 261023 labels, by the model of every
     fold, and reported on its own line, apart from the result over the folds. Assumption: the
     metrics topic ([TASK-425](../../backlog/tasks/task-425%20-%20Decide-epic-10-metrics-score-and-final-bar-per-finding-any-finding-with-and-without-nephritis-intervals-over-datasource-groups-outline-score-DEC-170.md),
     decide metrics) says how the three models' scores are combined.
   - Training gives up about 1.0 to 2.8% of each finding's positives and 6.1% of the finding-free
     kidneys (option 5 of DIS-114).
3. **Three folds over whole datasource groups.** Every other datasource group with a kept kidney crop
   is in the test split of exactly one fold. Reason: with four folds, carcinoma has under 10
   positives in some fold in 62.6% of random assignments; with three, in 20.4%, and a searched
   assignment reaches 47 (fact D3).
4. **The folds come from a seeded search**, as in
   [DEC-108](DEC-108-epic3-split-test-and-validation-by-whole-groups.md) (epic 3 split): among
   random assignments of whole groups, the one whose smallest test fold holds the largest share of
   each finding's positives (the lowest share over the five findings and three folds is maximised).
   Floor: every test fold has at least 30 positives of every finding. If no assignment meets the
   floor, the folds are not fixed and the user is told. The assignment is fixed once, before any
   run, and is not changed after a result is seen.
5. **The validation split of a fold** is made of whole datasource groups among its training groups,
   about 15% of the kept crops, found by the same search, with at least 10 positives of every
   finding. It serves checkpoint and threshold choice only.
6. **The largest stone group is assigned like any other group.** It holds 952 of the 1,876 stone
   positives and matches no public set (fact D4). The stone result is given with and without it and
   inside it (rule 7 of DEC-170). How strongly it is sampled in the two folds that train on it is
   for the optimisation topic ([TASK-427](../../backlog/tasks/task-427%20-%20Decide-epic-10-optimisation-balancing-across-datasource-groups-and-findings-loss-weights-augmentation-folds-and-seeds-the-machine-DEC-170.md),
   decide optimisation).
7. **One check before the folds are fixed.** Two datasource groups with the same image size hold 84%
   of the stone crops (fact T2 of DIS-114). The task that builds the folds first counts near matches
   between these two groups and compares what the tables say about their origin. If they share an
   origin, they go into the same fold, and the user is told what that does to the stone counts.
8. **The baseline trains on 261023 only.** No public image is in the baseline's training or
   validation splits.
9. **The public kidney stone set is one comparison run, not a part of the baseline.** It enters as
   its own datasource group on the training side of every fold: distinct images only (8,376), the
   stone state from its class, the four other findings and all outlines unknown. It is admitted for
   later runs only if the stone score on the held-out groups of 261023 improves inside datasource
   groups and the specificity does not fall. Reason for the caution: the set states no reference,
   has one processed image format and 5,002 stone images against 1,876 stone positives of 261023
   (fact D6), so a model can learn the format instead of the stone.
10. **The Dhaka abdominal organ set is not admitted in stage 1.** Its kidney images carry normal or
    abnormal and no finding (fact D7). This is the answer, for stage 1, to the admission that point 2 of
    [DEC-174](DEC-174-epic10-dhaka-download-open-kidney-registration.md) (the two further public
    kidney sets) left open; the set stays downloaded.
11. **URI-CAD and Open Kidney are never training data** (rule 6 of DEC-170; DEC-194). The kidney
    images of 261023 that are near candidates of a URI-CAD image (4 images; fact D8) are left out of
    training and kept for testing.
12. **A scraped Roboflow Universe kidney datasource**, when one exists (none does today, fact D9),
    is admitted one at a time: its own `datasource_id` and datasource group, the training side only,
    after a fingerprint match against 261023 and the four public sets; an image that matches URI-CAD
    or Open Kidney is dropped.
13. **Storage**, as rules 12 to 14 of [DEC-175](DEC-175-epic9-dataset-preparation-splitting.md)
    (epic 9 dataset preparation): one new epic 10 sample table in `derived/` of `261023_plain`
    (crop, datasource group, state per finding, fold, role), never changed after it is written; the
    261023 part stays plain on machine01 and leaves it as enc1 only ([DEC-024](DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md), plain data never
    leaves machine01); public images are read from the public data root; no merged copy is made.
    Writing the table needs the user's ok on the task that carries it.

## Consequences

- One `data` task follows when this decision is accepted: the check of rule 7, the fold search and
  the sample table. It reads tables of 261023 and writes one new table in `derived/`; its table list
  goes to the user with the task.
- A configuration costs three training runs, and the comparison run of rule 9 three more.
- Epic 10 cannot report a finding result that pools the copy of Open Kidney with the folds.
- Outside the scope of epic 10: rule 8 of
  [DEC-193](DEC-193-epic1-public-hold-out-aul-group-to-test-sample-file-v4-retrain.md) (epic 1 public
  hold-out) states that Open Kidney has no copy in 261023; the match shows 494. Epic 1 (upper-abdomen
  anatomy) has these images in its test split (466 of 494), so its models did not train on them. The
  correction is for an epic 1 session.
- TASK-424 goes to Review when the user accepts this decision.

## Options not taken

- **The copy of Open Kidney inside the folds**: 20 of 514 Open Kidney images would be left to score.
  It would win only if the kidney outline test against the sonographers is not wanted.
- **Four or five folds**: carcinoma is not testable in every fold.
- **One test split of about 15%**, as epics 3 and 7: 13 to 82 finding crops per finding in the test
  split (rule 7 of DEC-170).
- **The largest stone group out of training, or out of testing**: half of the stone data lost, or
  the largest source never tested.
- **The public stone set in the baseline**: a weak label in one image format would be about 73% of the
  stone positives (5,002 of 6,878, before duplicate removal inside the set).
- **The Dhaka "normal" kidney images as negatives**: 261023 has 6,202 finding-free kidneys, and 31
  Dhaka images carry both normal and abnormal.
