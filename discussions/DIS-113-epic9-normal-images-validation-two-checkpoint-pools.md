---
id: DIS-113
title: Epic 9 - normal images for the validation split, and two checkpoint pools per run (malignancy, abnormal)
status: concluded
created: 2026-12-10
outcomes: [DEC-198, DEC-199]
related: [DIS-107, DEC-114, DEC-171, DEC-175, DEC-179, DEC-186, DEC-188, EXP-013]
---
# DIS-113: Epic 9 - normal images for validation, and two checkpoint pools

Research assistant session (`/assist`, theory mode, scope: epic 9, breast ultrasound diagnosis), 2026-12-10.

## Question

The user wants the trade-off of sensitivity and specificity for "normal or abnormal" followed while a
model trains. Rule 16 (finding the lesion) of [DEC-186](../decisions/DEC-186-epic9-metrics.md) (epic 9
metrics) could not give it: the validation split, the public set BUSI_WHU, has no normal images. Later
the same day the user asked for two checkpoint pools in one run, one for the malignancy score and one
for the abnormal score, each with its own validation and test split.

## Facts

1. **BUS-UCLM** (public set, DOI 10.17632/7fvgj4jsp7.3) was downloaded on 2026-12-10: 1,367 files,
   337,879,300 bytes, every SHA-256 equal to the source's listing. Its own label file gives 683 images
   of 38 patients: 419 normal, 174 benign, 90 malignant; 33 of the 35 patients with normal images also
   have lesion images. No image was opened.
2. **Marks are a shortcut in BUS-UCLM.** Its label file flags measurement marks on 144 of 264 lesion
   images (55%) and 10 of 419 normal images (2%); Doppler on 37 images (36 of them lesion images);
   6 images as "combined", a word the file does not explain.

   | Images kept | Benign | Malignant | Normal | Total |
   |---|---|---|---|---|
   | all | 174 | 90 | 419 | 683 |
   | without Doppler and combined | 156 | 71 | 413 | 640 |
   | also without marks | 81 | 36 | 404 | 521 (37 patients) |

   Table 1. BUS-UCLM images by source class after each exclusion, counted from the set's own label file.
3. **BCMID** (public set, DOI 10.5281/zenodo.19402690): only the zip's file list was read (282,005
   bytes of 12.9 GB, with the user's ok) and joined with the set's public label table. 1,050 ultrasound
   images of 332 patients.

   | Patient label (BI-RADS category) | Patients | Ultrasound images | Images per patient, median (range) |
   |---|---|---|---|
   | Normal (1) | 50 | 116 | 2 (1 to 9) |
   | Benign (2, 3) | 214 | 644 | 2 (1 to 15) |
   | Malignant (4, 5, 6) | 63 | 280 | 4 (1 to 16) |
   | none (0) | 5 | 10 | 2 (1 to 3) |

   Table 2. Ultrasound images of BCMID per patient label. The ultrasound files are 362 MB of the 12.9 GB.

   Two limits. The labels are per patient and follow the BI-RADS category exactly, so "malignant" is a
   human reader's category here and not a biopsy result, and an image of a benign or malignant patient
   may show no lesion. The file list holds no masks.
4. **Lesion-free training images are few:** in fold 1, 92 of 5,599 (70 of source class normal and 22
   that the labelers closed as "no breast disease"); in the fold that holds out the BUSI copies, 22 of
   about 7,022 ([sample table record](../datasets/261023/breast_e9_sample_table.md), Table 5, and
   [fold record](../datasets/261023/breast_e9_folds.md), Table 2).
5. **Code:** the training loop has selection groups with surviving checkpoints
   ([DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md), checkpoint
   selection in two groups, made for epic 3, spot liver diseases) and the epic 9 rule (a window around the
   best mean Dice), but not both in one run. The sample file and the trainer know train, validation and
   test only. The lesion-present score is stored per image at every epoch; its AUC is not computed then.

## Options considered

- **Validation for normal against abnormal.** (a) BUS-UCLM as a second validation split: chosen. (b) The
  70 normal images of the BUSI copies: no download, but the only test with normal images is lost and 22
  lesion-free training images stay. (c) BUS-UCLM split by patient into validation and test: both halves
  share one hospital and one scanner, with about 19 patients each. (d) Lesions of BUSI_WHU against normals
  of BUS-UCLM: the score could separate the two hospitals instead of lesion from normal.
- **Checkpoints.** (a) Two pools, one chosen checkpoint each: chosen. (b) One checkpoint for both
  questions: simpler to serve, and as good if both pools choose the same epoch; the first run shows that.
- **The first run.** (a) Hold it until the new recipe is ready: chosen, because a recipe changed after a
  look at the BUS-BRA test result weakens that test. (b) Run it as planned and repeat fold 1 later, for
  about 1 USD (estimate from [DEC-188](../decisions/DEC-188-epic9-optimisation.md), epic 9 optimisation: 14 USD for 13 runs).

## Conclusion

The user accepted the three points on 2026-12-10 ("ok, accept all three"): the two pools with BUS-UCLM
as validation of the abnormal score; more draws of lesion-free training images, with the first run held;
and the reading of BCMID's file list. The rules are in
[DEC-198](../decisions/DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md) (epic 9, two checkpoint pools).

## Open questions

1. BCMID as a second test split with normal images: answered by the user on 2026-12-10,
   [DEC-199](../decisions/DEC-199-epic9-bcmid-second-test-normal-against-abnormal.md) (BCMID as a second
   test for normal against abnormal).
2. A pass level for the abnormal score: the user chooses it after the first validation values.
