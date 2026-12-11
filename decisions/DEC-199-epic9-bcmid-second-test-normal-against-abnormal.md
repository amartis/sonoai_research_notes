---
id: DEC-199
title: Epic 9 - the public set BCMID is a second test split for normal against abnormal in every fold, never trained on, scored after training only
status: accepted
area: [datasets, training]
created: 2026-12-10
from: [DIS-113]
related: [DEC-142, DEC-175, DEC-179, DEC-186, DEC-198]
superseded_by:
---
# DEC-199: Epic 9 - BCMID as a second test for normal against abnormal

**Status: accepted** by the user on 2026-12-10 ("ok" to: download only the ultrasound files of BCMID and use
it as a second test for normal against abnormal in every fold). Points marked "Detail" were set by the session
while writing and were not put to the user one by one.

**Changed on 2026-12-11** by the user, after the match of both public sets ([TASK-496](../../backlog/tasks/task-496%20-%20Epic-9-match-BUS-UCLM-against-the-breast-images-DEC-198-rule-3.md), fingerprint match of
BUS-UCLM and BCMID; counts in [public_match_e9_bus_uclm_bcmid](../datasets/261023/public_match_e9_bus_uclm_bcmid.md)):
7 images of BCMID are left out of the images used (point 3). They are near copies shared by different
patients (2 normal, 5 benign); one picture appears for 5 patients, labelled normal for 2 and benign for 3.
One more benign image is an empty file at the source and cannot be used. 114 normal images remain.

## Context

[DEC-198](DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md) (epic 9, breast ultrasound diagnosis: two
checkpoint pools per run) chooses one checkpoint for "normal or abnormal". Its only test with normal images is
the copies of the public set BUSI: 70 normal images, in one of seven folds. BCMID (DOI
10.5281/zenodo.19402690, one hospital in Alexandria) has 1,050 ultrasound images of 332 patients, 116 of them of
50 patients labelled normal; the counts and their limits are fact 3 of
[DIS-113](../discussions/DIS-113-epic9-normal-images-validation-two-checkpoint-pools.md) (epic 9, normal images
for validation).

## Decision

1. **Role.** BCMID is a test split for normal against abnormal in every fold and for the final models. It never
   trains, validates or chooses anything.
2. **What it does not test.** It is no part of claim 1 of the mission (benign against malignant with a biopsy
   reference): its malignant label follows the BI-RADS category (4, 5 or 6) and no biopsy result is stated. It
   has no masks, so it gives no outline score. It has no bar.
3. **Images used.** The ultrasound images of the 327 patients with a label (116 normal, 644 benign, 280
   malignant); the 5 patients of BI-RADS category 0 (10 images) are left out. Before use, the images are matched
   against the project's breast images and the other public sets.
4. **What is read.** Detail: the specificity on the 116 normal images at the detection threshold of rule 5 of
   DEC-198 comes first, because the label "normal" of a patient holds for each of the patient's images. The label of a benign
   or malignant patient does not: an image may show no lesion. So the sensitivity is given per patient (called
   abnormal when at least one image is), with the specificity per patient next to it, and the curve and its AUC
   per patient on the highest score of the patient's images.
5. **The number of images is a confounder per patient.** Detail: a malignant patient has a median of 4 images
   and a normal one 2, and the highest of more scores is higher by chance. The report gives the per-patient
   lines also by number of images.
6. **Scored after training only,** with the chosen checkpoints of the two pools. Detail: not at every epoch, unlike
   the test split of a fold, because the same images serve all folds. Every scoring goes on the list of test
   looks (rule 14 of [DEC-186](DEC-186-epic9-metrics.md), epic 9 metrics).
7. **Storage.** Only the ultrasound files and the label table are kept in the common box public folder; the
   mammograms and the patients' report files are not downloaded.

## Consequences

- A specificity of 0.80 on 116 images has a 95% confidence interval of about plus or minus 0.07 (normal
  approximation, per image, this session's estimate), and wider in fact, because they come from 50 patients.
- The zip's own checksum cannot be checked on a part of it; each file is checked against the size and CRC-32 in
  the zip's file list instead.
- The common box had 7.2 GB free before the download, below the 10 GB of point 3 of
  [DEC-142](DEC-142-epic4-disease-label-public-sets-common-box.md) (disease-label sets in the common box public
  folder); the user allowed this one exception.
- Whether the images carry measurement marks is not known; the set's table has no such column.
- One command must score the chosen checkpoints of a finished run on images outside its sample file's splits; it
  serves the sealed set BrEaST too.
