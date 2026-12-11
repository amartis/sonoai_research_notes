---
id: DEC-198
title: Epic 9 - two checkpoint pools per run (malignancy and abnormal), BUS-UCLM as validation split of the abnormal score, lesion-free training images drawn more often, first run held until this is built
status: accepted
area: [training, datasets]
created: 2026-12-10
from: [DIS-113]
related: [DEC-114, DEC-171, DEC-175, DEC-179, DEC-186, DEC-188]
superseded_by:
---
# DEC-198: Epic 9 - two checkpoint pools, and BUS-UCLM as validation of the abnormal score

**Status: accepted** by the user on 2026-12-10 ("ok, accept all three"). The user accepted: the two
pools and their validation and test splits, more draws of lesion-free images, and holding the first
run. Points marked "Detail" were set by the session while writing and were not put to the user one by one.

**Changed on 2026-12-11** by the user, after the match of both public sets ([TASK-496](../../backlog/tasks/task-496%20-%20Epic-9-match-BUS-UCLM-against-the-breast-images-DEC-198-rule-3.md), fingerprint match of
BUS-UCLM and BCMID; counts in [public_match_e9_bus_uclm_bcmid](../datasets/261023/public_match_e9_bus_uclm_bcmid.md)):
4 images of BUS-UCLM are left out of the second validation split of rule 3. They are all the images of one
patient code (3 normal, 1 malignant) and exact copies of images under another code, so the two codes are
probably one patient and the copies would count twice. The counts of rule 3 go down by these images. Also left out, by the
user on the same day: 3 benign images of one patient whose mask has another size and shape than the image, so the
outline does not fit. The second validation split then holds 633 images (153 benign, 70 malignant, 410 normal), 515
of them unmarked (79, 35, 401).

## Context

Epic 9 (breast ultrasound diagnosis) answers two questions per image: benign or malignant, and normal or
abnormal. Under [DEC-186](DEC-186-epic9-metrics.md) (epic 9 metrics) one checkpoint, chosen for the first
question, served both, and the validation split had no normal images. The facts and options are in
[DIS-113](../discussions/DIS-113-epic9-normal-images-validation-two-checkpoint-pools.md) (epic 9, normal
images for validation and two checkpoint pools).

## Decision

1. **Two checkpoint pools in one training run,** each with its own validation split and its own chosen
   checkpoint. This replaces the one checkpoint per run of rule 13 (checkpoint selection) of DEC-186.

   | | Malignancy pool | Abnormal pool |
   |---|---|---|
   | Question | benign or malignant | normal or abnormal |
   | Validation split | BUSI_WHU; BUS-BRA in the fold that tests BUSI_WHU | BUS-UCLM, unmarked images |
   | Chosen checkpoint | highest validation AUC of the malignancy score among the epochs within 0.02 of the best validation mean Dice (rule 13 of DEC-186, unchanged) | highest validation AUC of the lesion-present score |
   | Test split | each held-out datasource group, then the sealed set BrEaST | the fold that holds out the BUSI copies (265 benign, 117 malignant, 70 normal); detection rate only elsewhere |
   | Output in use | malignancy score and outline | whether the image is called abnormal |

   Table 1. The two pools.
2. **The abnormal pool keeps the 3 epochs with the highest validation AUC.** The highest is the chosen
   checkpoint; the other two are reported and never used for a choice. Detail: ties go to the earlier
   epoch. The removal rules of [DEC-114](DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md)
   (checkpoint selection in two groups) are not used, because with one criterion they leave one checkpoint.
3. **BUS-UCLM is the second validation split in every fold and for the final models.** It never trains and
   is never a test split. It is an admitted public set for this role only. This departs from rule 10 (one
   whole datasource group is the validation split) of
   [DEC-175](DEC-175-epic9-dataset-preparation-splitting.md) (epic 9 dataset preparation and splitting).
   - Left out: 37 Doppler images (rule 5 of DEC-175, what is left out) and 6 images flagged "combined".
   - The choice reads the images without measurement marks (81 benign, 36 malignant, 404 normal). The same
     measures on all 640 images are reported next to it.
   - The lesion images and the normal images both come from BUS-UCLM, never lesions of one set against
     normals of another.
   - Before it is used, its images are matched against the project's breast images and the other public sets.
4. **Scored at every epoch on BUS-UCLM:** the AUC of the lesion-present score and the specificity at
   sensitivities of 0.90, 0.95 and 0.98. The other splits keep their epochs (rule 9 of
   [DEC-188](DEC-188-epic9-optimisation.md), epic 9 optimisation: validation and test every epoch, the test
   watched only; training every 5 epochs).
5. **The lines of rule 16 (finding the lesion) of DEC-186 are read from the abnormal pool's chosen
   checkpoint,** with the malignancy pool's next to it. Detail: the detection threshold is still fitted on
   the lesion images of the first validation split (sensitivity at least 0.95), and its specificity is read
   on BUS-UCLM. The lesion-present score now chooses a checkpoint, which rule 16 excluded; it still has no
   bar and is part of no claim.
6. **The verdicts of DEC-186 do not change.** The malignancy bar, claim 1 and the outline level use the
   malignancy pool's checkpoint alone, on all lesion images. Detail: the report adds the two checkpoints
   used together, as information: per test split, the share of malignant images not called abnormal.
7. **Lesion-free training images are drawn more often.** "No lesion" becomes a class of the repeat-factor
   sampling of rule 2 of DEC-188, with the same t = 0.2. It repeats them about 3.5 times in fold 1 (92 of
   5,599 images, about 5% of the draws) and about 8 times in the fold that holds out the BUSI copies (22 of
   about 7,022, about 2% of the draws).
8. **The first run waits.** Round 1 of DEC-188 (fold 1, seed 0;
   [EXP-013](../experiments/EXP-013-epic9-round1-fold1-seed0.md), the record of the first run) starts after
   rules 1 to 7 are built and its record is updated, still with the user's ok on the cost.

## Consequences

- **The abnormal choice is noisy.** At an AUC of 0.90 the 95% confidence interval on the 521 unmarked images
  is about plus or minus 0.04 per image (Hanley and McNeil 1982, doi:10.1148/radiology.143.1.7063747; this
  session's estimate), and wider in fact, because they come from 37 patients. Epochs that are close are
  ranked partly by chance.
- **The test is small.** 70 normal images give a specificity of 0.80 an interval of about plus or minus 0.09,
  for one fold only, whose model trains on 22 lesion-free images. The public set BCMID has 116 normal images
  of 50 patients and is the second test since [DEC-199](DEC-199-epic9-bcmid-second-test-normal-against-abnormal.md)
  (BCMID as a second test for normal against abnormal).
- Whether marks are as uneven between lesion and normal images in the BUSI copies is not checked; the report
  should give that test without marked images too, where the sample table flags them.
- In use, an image passes through two checkpoints when the pools choose different epochs.
- BUS-UCLM can no longer be a test split. Reversing this is cheap before the first run; afterwards the
  abnormal results would have to be made again.
- No pass level is set for the abnormal score; the user chooses it after the first validation values.
- New code and tables are board tasks with the label `epic9`.
