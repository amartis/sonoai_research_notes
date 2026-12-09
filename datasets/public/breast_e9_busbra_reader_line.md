# Epic 9 human-reader line on BUS-BRA: the BI-RADS category of the public set BUS-BRA's own human reader against biopsy

[TASK-412 (epic 9 human-reader line on BUS-BRA)](../../../backlog/tasks/task-412%20-%20Epic-9-human-reader-line-on-BUS-BRA-the-BI-RADS-category-of-the-sets-own-human-reader-against-the-biopsy-result-AUC-sensitivity-and-specificity-per-category-threshold-95-intervals-dataset-record-DEC-168-rule-10.md) for rule 10 (benchmark: a human-reader line next to the model) of [DEC-168 (the epic 9 mission, breast ultrasound diagnosis)](../../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md). Date: 2026-12-03. Agent: `dev02/data-t412-busbra-reader-line`. Notebook: `notebooks/data/e9-busbra-reader-line.ipynb` (committed without outputs).

Terms: *BUS-BRA* is a public set (a collection published by others, kept apart from the project datasets, [DEC-074](../../decisions/DEC-074-project-dataset-and-public-image-collection.md)) of 1,875 breast ultrasound images of 1,064 cases (patient grouping, column `Case`), each with a biopsy class and a BI-RADS category (Breast Imaging Reporting and Data System, the graded report category) of 2, 3, 4 or 5. The *human reader* is the physician who gave that category: per the literature records, a senior ultrasonographer ([clinical study](../../literature/epic9-breast-ultrasound-clinical-study.md), table of public sets). AUC is the area under the receiver operating characteristic curve. A *positive call* is a rule that counts a category as "malignant predicted". Sensitivity is the share of biopsy-malignant images called positive; specificity is the share of biopsy-benign images called negative.

## Summary

1. **The human reader's BI-RADS category separates malignant from benign with AUC 0.889 (95% CI 0.871 to 0.907; n = 1,875 images, 1,064 cases, 607 malignant, 1,268 benign).** Interval: bootstrap resampling whole cases, 5,000 draws, seed 20261203; AUC is the Mann-Whitney AUC of the ordered category (ties count one half).
2. **"Category 4 or higher" (biopsy recommended) gives sensitivity 93.2% (91.0 to 95.0) and specificity 77.6% (75.2 to 79.8).** Category 3 or higher: 98.4% (97.0 to 99.1) and 43.5% (40.8 to 46.3). Category 5 only: 25.2% (21.9 to 28.8) and 99.7% (99.2 to 99.9).
3. **Per test split (fold k of BUS-BRA's 5-fold list; the shipped test fold, column `kFold`) the AUC runs from 0.858 to 0.922** (each fold holds 365 to 385 images and 212 to 214 cases). Every fold is large enough for an interval; the model to be compared should be scored on the same test folds.
4. **The BI-RADS category is nearly ordered by risk:** malignant share 1.8% in category 2, 6.7% in 3, 59.6% in 4, and almost all of category 5 (a benign count under 5, so the share is not shown).
5. Four limits (below) mean this line is a reference, not a ceiling: the reader saw more than one image, all cases went to biopsy, there is one reading per case, and the reader's method is described in the paper of the public set BUS-BRA, which this record has not read in full.

## Tables read

BUS-BRA case table (`bus_data.csv`, columns `ID`, `Case`, `Pathology`, `BIRADS`) and 5-fold list (`5-fold-cv.csv`, columns `ID`, `kFold`), read only, from the common box public folder. No image opened; no table written. The two tables join one to one on `ID` (1,875 of 1,875), the class column of both agrees, no missing value, BI-RADS holds only 2, 3, 4 and 5. All 1,064 cases have one biopsy class; <5 cases have images in two BI-RADS categories. Each case lies in one test fold only (0 of 1,064 split).

## Resampled unit

**The unit resampled is the case (`Case`), not the image.** The inventory ([TASK-401 record](breast_e9_inventory.md)) found `ID` per image and `Case` the patient grouping (811 cases have 2 images). A bootstrap draw takes 1,064 cases with replacement (212 to 214 per fold) and keeps all images of a case. **Wilson intervals (for shares, sensitivity and specificity) treat images as independent**, although 811 cases have 2 images of one lesion side, so they are somewhat too narrow. As a check, the case-bootstrap 95% intervals for sensitivity and specificity (overall) are in Table 3: they are wider by a factor of about 1.4 in width (sensitivity at category 4 or higher: 90.3 to 95.9 against 91.0 to 95.0). Whether one `Case` is exactly one person rests on the authors of BUS-BRA.

## Results

| BI-RADS | benign images | malignant images | cases | malignant share, % (95% Wilson CI) |
|---|---|---|---|---|
| 2 | 552 | 10 | 304 | 1.8 (1.0 to 3.2) |
| 3 | 432 | 31 | 279 | 6.7 (4.8 to 9.3) |
| 4 | 280 | 413 | 393 | 59.6 (55.9 to 63.2) |
| 5 | <5 | 153 | 89 | not shown (benign count under 5) |

Caption: Table 1. Images and biopsy class per BI-RADS category (n = 1,875 images; 1,064 cases, the <5 cases with images in two categories are counted in each). Counts of 1 to 4 are shown as <5.

| Positive call | Sensitivity, % (95% Wilson CI) | Specificity, % (95% Wilson CI) |
|---|---|---|
| Category 3 or higher | 98.4 (97.0 to 99.1) | 43.5 (40.8 to 46.3) |
| Category 4 or higher | 93.2 (91.0 to 95.0) | 77.6 (75.2 to 79.8) |
| Category 5 | 25.2 (21.9 to 28.8) | 99.7 (99.2 to 99.9) |

Caption: Table 2. Sensitivity (607 malignant images) and specificity (1,268 benign images) of the human reader's category at three positive calls, all 1,875 images. Wilson intervals treat images as independent.

| Positive call | Sensitivity, case-bootstrap 95% CI | Specificity, case-bootstrap 95% CI |
|---|---|---|
| Category 3 or higher | 96.7 to 99.7 | 39.8 to 47.3 |
| Category 4 or higher | 90.3 to 95.9 | 74.5 to 80.7 |
| Category 5 | 20.5 to 30.0 | 99.2 to 100.0 |

Caption: Table 3. The same estimates as Table 2 with 95% percentile intervals from 5,000 case-bootstrap draws (seed 20261203).

| Test fold | Images (cases) | Malignant / benign images | AUC (95% CI) | Cat. 3+ sens / spec, % | Cat. 4+ sens / spec, % | Cat. 5 sens / spec, % |
|---|---|---|---|---|---|---|
| 1 | 376 (212) | 122 / 254 | 0.909 (0.877 to 0.938) | 100.0 (96.9 to 100.0) / 43.7 (37.7 to 49.8) | 98.4 (94.2 to 99.5) / 75.6 (70.0 to 80.5) | 29.5 (22.1 to 38.1) / 100.0 (98.5 to 100.0) |
| 2 | 385 (213) | 125 / 260 | 0.922 (0.890 to 0.950) | 100.0 (97.0 to 100.0) / 41.2 (35.3 to 47.2) | 96.8 (92.1 to 98.7) / 81.2 (76.0 to 85.4) | 27.2 (20.2 to 35.6) / 100.0 (98.5 to 100.0) |
| 3 | 366 (213) | 120 / 246 | 0.858 (0.805 to 0.905) | 96.7 (91.7 to 98.7) / 39.0 (33.1 to 45.2) | 89.2 (82.3 to 93.6) / 75.2 (69.4 to 80.2) | 25.0 (18.1 to 33.4) / 99.2 (97.1 to 99.8) |
| 4 | 365 (214) | 119 / 246 | 0.885 (0.843 to 0.920) | 100.0 (96.9 to 100.0) / 48.0 (41.8 to 54.2) | 90.8 (84.2 to 94.8) / 78.5 (72.9 to 83.1) | 19.3 (13.2 to 27.3) / 99.2 (97.1 to 99.8) |
| 5 | 383 (212) | 121 / 262 | 0.871 (0.819 to 0.916) | 95.0 (89.6 to 97.7) / 45.8 (39.9 to 51.9) | 90.9 (84.5 to 94.8) / 77.5 (72.0 to 82.1) | 24.8 (18.0 to 33.2) / 100.0 (98.6 to 100.0) |

Caption: Table 4. The human reader's category scored on each fold of the 5-fold list (test split) (total 1,875 images). AUC intervals: 2,000 case-bootstrap draws per fold, seed 20261203 plus the fold number; sensitivity and specificity intervals: Wilson (images as independent). No fold is too small for an interval (at least 119 malignant and 246 benign images each). The fold-to-fold range of AUC (0.858 to 0.922) is of the size of the interval of one fold, so one fold alone cannot rank two readers or models that differ by a few points of AUC.

Per fold and category (benign / malignant images; counts of 1 to 4 shown as <5), in the notebook output: category 2 holds 0 to 6 malignant images per fold, category 3 holds <5 to 11, category 4 holds 77 to 87 and category 5 holds 23 to 36. Rates with large denominators are shown even where the count behind them is under 5.

## Limits

1. **The human reader saw more than the single image.** BUS-BRA's category belongs to the examination (other views, the case's history), not to one image; an image-only model sees less, so a model that matches this line sees more than it should need.
2. **Every case went to biopsy**, so the case mix is that of women sent to biopsy, not of screening: category 2 and 3 cases here are those that still had a biopsy, and the specificity at category 4 or higher (77.6%) applies to that mix only.
3. **One reading per case**, so no agreement between human readers (kappa) and no spread between readers can be measured; the line is one reader's.
4. **How the category was given.** The literature records (public sets and benchmark study, section A, and the clinical study) say BUS-BRA's BI-RADS was given by a senior ultrasonographer (abstract of the Medical Physics paper, DOI 10.1002/mp.16812, read through Europe PMC; Zenodo record DOI 10.5281/zenodo.8231412). Whether the reader knew the other views, history or the biopsy result, and whether the category was given before or after the biopsy, is **unverified**: the paper's full text was not read here.
5. Also: the reference standard is biopsy; 4A, 4B and 4C are not separated in BUS-BRA (it holds plain 4), so a "category 4 or higher" call is not comparable with a reader line from a public set that subdivides 4.

## Method (decided before the run)

Resampling by `Case`, 5,000 draws overall and 2,000 per fold, fixed seeds above; AUC of the ordered category with ties as one half; Wilson 95% intervals for shares, sensitivity and specificity; per fold on each fold. No test of a difference was made; nothing here is a decision.
