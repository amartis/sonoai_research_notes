# Epic 9 inventory of the downloaded public breast sets (images, patients, classes, BI-RADS, masks, reference standard)

[TASK-401 (epic 9 inventory of the downloaded public breast sets)](../../../backlog/tasks/task-401%20-%20Epic-9-inventory-of-the-downloaded-public-breast-sets-images-patients-classes-BI-RADS-masks-and-reference-standard-from-each-sets-own-metadata-files-BUS-BRA-id-per-patient-or-per-image-BUS-CoT-categories-after-unpacking-DEC-168.md) for [DEC-168](../../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md) (the epic 9 mission, breast ultrasound diagnosis: rule 3 admits public sets one by one, rule 9 opens lesion types after the categories are counted). Date: 2026-12-03. Agent: `dev02/data-t401-breast-inventory`.

**Status: descriptive counts, complete counts of each set (no sample, so no confidence intervals); nothing is decided here.** Reporting checklists (CLAIM, Checklist for Artificial Intelligence in Medical Imaging; STARD, Standards for Reporting of Diagnostic Accuracy; expansions from memory, unverified): not applicable, no model is trained or tested.

Terms: a *public set* is a collection published by others and kept apart from the project datasets ([DEC-074](../../decisions/DEC-074-project-dataset-and-public-image-collection.md)); each public set is one *datasource* (global glossary: one origin of images). *Source class* is the class a datasource states for an image ([epic 9 terms](../../../docs/glossary/epic9-breast-ultrasound-diagnosis.md)). *Human reader* is a physician who interprets the examination.

## Summary

1. **The BUS-BRA `ID` column is per image (1,875 unique values for 1,875 rows); the `Case` column is the patient grouping (1,064 values).** The 2026 benchmark that counted 1,875 unique ids ([study](../../literature/epic9-breast-ultrasound-public-sets-benchmark-study.md), section B3 (patient leakage)) read the `ID` column. Whether one `Case` is exactly one person rests on the public set's authors (Zenodo record, DOI 10.5281/zenodo.8231412): the table holds no second key to check it.
2. **The shipped test folds are by patient, the validation lists are not.** In the 5-fold and the 10-fold file, 0 of 1,064 cases have images in more than one test fold. Inside the training split of the fold lists, the validation flags split cases: 201 to 216 of about 851 cases (5-fold) and 221 to 245 of about 958 cases (10-fold) have images in both training and validation. Use the test folds as given; make validation by case.
3. **BUSI_WHU has a usable patient index** (816 patients, 927 images, no patient with both classes). **BUSI (Kaggle copy) has no patient column.**
4. **BUS-CoT is a mixture of 11 datasources and holds copies of BUS-BRA (1,875 images, 1,064 patients), BUSI (780) and UDIAT (163).** 2,818 of its 11,439 images come from public sets of this table or the epic 9 candidate list. Datasource grouping must treat the datasources inside BUS-CoT as their original datasources, or a test on whole datasource groups not seen in training leaks.
5. **BUS-CoT file count explained:** 47,266 PNG files = 11,439 images x (raw + cropped) + 9,855 lesion masks + 9,322 mask visualisations (counts from the archive listing). Nothing is extracted; the unpacking still waits for the user's ok (see "What waits").

## Method and tables read

| Public set | Table or listing read | How | Written |
|---|---|---|---|
| BUS-BRA | case table (`bus_data.csv`), 5-fold and 10-fold lists | pandas, columns and aggregates only | none |
| BUSI_WHU | patient spreadsheet (one sheet, 927 rows) | pandas, aggregates only | none |
| BUSI (Kaggle copy) | folder listing of the extracted copy | file names parsed in memory, counted | none |
| BUSI audit list | CSV of Pawlowska et al. (Mendeley DOI 10.17632/k8t3gnx9h6.1, 19,376 bytes) | fetched from the Mendeley public interface into the session scratch folder, not into the repo or a data root | scratch only |
| BUS-CoT | zip central directory (member list), the README member, and 2 of the 6 JSON members (`BUS-Expert` and `lesion` files), read from the archive in memory | `zipfile`, nothing extracted; only keys, counts of short categorical fields and per-patient counts were printed; the reasoning text and captions were never printed or kept | none |
| Chinese report set | its dataset record only | no report text read | none |

Caption (unnumbered): the tables, listings and archive members read for this inventory, how each was read and what was written; 6 rows, one per public set or source.

No image was opened, rendered or described. Counts below say their source in the caption (case table, fold list, folder listing, archive listing, JSON member).

## Table 1. Cross-set table

| Public set | Images | Patients | Classes (source class counts) | Reference standard as stated | Patient ids usable for splitting | Licence |
|---|---|---|---|---|---|---|
| BUS-BRA | 1,875 | 1,064 cases | benign 1,268; malignant 607; BI-RADS 2 / 3 / 4 / 5 = 562 / 463 / 693 / 157 | biopsy (Zenodo record and the stage 1 study (census of public ultrasound sets for epic 4); the table has `Pathology` and a `Histology` column of 28 values) | yes (`Case`; test folds by case) | CC BY 4.0 (Zenodo) |
| BUSI_WHU | 927 | 816 | benign 560; malignant 367 | not stated in the spreadsheet | yes (`patient_index`) | CC BY 4.0 (Mendeley) |
| BUSI, Kaggle copy | 780 | none (600 stated by the paper, not in the files) | benign 437; malignant 210; normal 133 | not stated | no | CC0 set by the uploader; authors' licence not seen (usable under [DEC-143](../../decisions/DEC-143-public-sets-no-licence-usable.md), published public sets with no licence stated are usable) |
| BUS-CoT | 11,439 | 4,838 | pathology field: benign 4,856; malignant 4,514; none 1,813; negative 133; "gene" 101; follow-up 22; 108 first-level category names | `pathology_histology` field (histopathology per the dataset paper, DOI 10.1038/s41597-026-06702-9, unverified); web and literature-figure images are mixed in | partly (see section BUS-CoT) | CC BY 4.0 (figshare) |
| Chinese report set, breast part | 8,086 | 4,035 report numbers (record only) | none, free report text | the report | not known (report text not read) | none stated (usable under DEC-143) |

Caption: counts per public set from the sources named in the sections below; n is the image count of each row. The Chinese set row is the dataset record's numbers ([record](../../../docs/datasets/public/chinese-us-reports-li2024.md)); no report text was read.

## BUS-BRA

Source: case table `bus_data.csv` (10 columns: `ID`, `Case`, `Histology`, `Pathology`, `BIRADS`, `Device`, `Width`, `Height`, `Side`, `BBOX`) and the two fold lists. n = 1,875 images.

- **Images per case:** 253 cases have 1 image, 811 cases have 2 images (mean 1.76). The two images of a case are the left and the right side (`Side`: left 811, right 811, single 253). So one case is one person with one lesion image per side, or a single-side examination.
- **Within a case:** 0 cases with two `Pathology` values, 0 with two devices, 1 case with two BI-RADS values.
- **Cross table, `Pathology` by BI-RADS category (images):**

| BI-RADS | benign | malignant | all |
|---|---|---|---|
| 2 | 552 | 10 | 562 |
| 3 | 432 | 31 | 463 |
| 4 | 280 | 413 | 693 |
| 5 | 4 | 153 | 157 |
| all | 1,268 | 607 | 1,875 |

Caption: Table 2. Class by BI-RADS category in BUS-BRA (case table, n = 1,875 images). 10 of 562 (1.8%) BI-RADS 2 images and 31 of 463 (6.7%) BI-RADS 3 images are malignant by the table's `Pathology`; 280 of 693 (40.4%) BI-RADS 4 images are benign. The BI-RADS category is the public set's own human reader's category, so this is the data for the human-reader line of [TASK-412 (human-reader line on BUS-BRA)](../../../backlog/tasks/task-412%20-%20Epic-9-human-reader-line-on-BUS-BRA-the-BI-RADS-category-of-the-sets-own-human-reader-against-the-biopsy-result-AUC-sensitivity-and-specificity-per-category-threshold-95-intervals-dataset-record-DEC-168-rule-10.md).

- **Devices (images / cases):** GE Logiq 7 902 / 488; GE Logiq 5 809 / 490; Toshiba Aplio 300 139 / 72; U-Systems 25 / 14 (each case has one device). Malignant share per device: 285 of 902 (31.6%), 243 of 809 (30.0%), 68 of 139 (48.9%), 11 of 25 (44%). Three of four devices have a similar share; Toshiba has a higher one. A device is a site proxy for a test on whole datasource groups not seen in training only if the user defines it so (a research choice, not made here).
- **Masks:** 1,875 mask files, one per image (record counts, folder listing).
- **Fold lists (5-fold and 10-fold):** columns `ID`, `Pathology`, `kFold` (the test fold of an image), `valid_1` to `valid_k`. Per row, `valid_k` is empty for the images of test fold k, and 1 or 0 for the rest (about 80% are 0, 20% are 1; read as training and validation, an inference from the pattern, not stated in the file). Test fold sizes: 5-fold 376, 385, 366, 365, 383; 10-fold 181 to 193.
- **By patient?** Test folds: yes, 0 of 1,064 cases in more than one fold, in both files. Validation flags: no (counts in the summary).

## BUSI_WHU

Source: patient spreadsheet, one sheet, 13 columns (patient index, class 0 or 1, image name, scale in pixel per cm with 4 scale categories, mask area and diameters). n = 927 images, 816 patients.

| Class | Images | Patients |
|---|---|---|
| benign (0) | 560 | 560 |
| malignant (1) | 367 | 256 |
| all | 927 | 816 |

Caption: Table 3. BUSI_WHU images and patients per class (patient spreadsheet). 0 patients have images of both classes. Images per patient: 1 image 778 patients, 2: 15, 3: 4, 4: 6, 5: 5, 6: 2, 7: 3, 8: 2, 9: 1 (38 patients with more than one image, all with one class). Masks: 927 (the record's folder count). No device, site, BI-RADS or reference-standard column.

## BUSI, Kaggle copy

Source: folder listing of the extracted copy. n = 780 images.

| Class folder | Images | Mask files | Images with more than 1 mask |
|---|---|---|---|
| benign | 437 | 454 | 16 (15 with 2, 1 with 3) |
| malignant | 210 | 211 | 1 (2 masks) |
| normal | 133 | 133 | 0 |

Caption: Table 4. BUSI (Kaggle copy) files per class folder (folder listing). 17 images have more than one mask (18 extra masks); every mask has an image and every image has a mask. No patient column, no BI-RADS, no reference standard.

**Public audit list** (Pawlowska, Karwat, Zolek; Data in Brief 48:109247, 2023; list on Mendeley, DOI 10.17632/k8t3gnx9h6.1, CC BY 4.0, fetched 2026-12-03). My counts from its CSV (587 rows, columns ID, filename, objection, annotation):

| Count | Value |
|---|---|
| Rows (a row is an image or a group of images that copy each other) | 587 |
| Images covered | 780 (every image once) |
| Rows with 2 or more images (duplicate groups) | 153 holding 346 images (193 beyond the first of each group) |
| Rows with no objection | 529 |
| Objection "axilla" | 44 rows, 70 images |
| Objection "needle" | 6 rows, 7 images |
| Objection "multiclass" (an image in two class folders) | 8 rows, 19 images |
| Images with an objection (axilla, needle, multiclass; no overlap) | 96 |

Caption: Table 5. BUSI audit list counts (audit CSV, n = 780 images). The study's numbers (155 copies, 70 axilla, 7 needle, at least 19 questionable labels; [study](../../literature/epic9-breast-ultrasound-public-sets-benchmark-study.md), section B1 (BUSI data quality)) agree for axilla (70), needle (7) and questionable labels (19). My 346 images in 153 groups equal the study's count given there; "155 copies" does not equal my 193 images beyond the first of a group, and I did not reconcile the two. The list also marks image annotations (text, measurement, pictogram, overlay, Doppler) in 151 of 587 rows; not used here.

## BUS-CoT

Source: the zip member list and two JSON members read in memory (nothing extracted). Archive layout: folder `BUS-Expert` has one sub-folder per image (11,439 folders); folder `BUS-Lesion` has two folders (test and trainval) of lesion crops; 6 JSON files and 1 README.

**Why 47,266 files, not 11,439.** Each of the 11,439 image folders holds a raw image and a cropped image (22,878 files), plus 9,855 lesion masks and 9,322 mask visualisations: 22,878 + 9,855 + 9,322 = 42,055 files in `BUS-Expert`. `BUS-Lesion` holds 5,211 lesion crops (4,338 trainval, 873 test). 42,055 + 5,211 = 47,266. The images are 11,439 and equal the stated count.

| Item | Count (source) |
|---|---|
| Images | 11,439 (`BUS-Expert` JSON) |
| Patient ids | 4,838 (equals the stated number); images per patient: 1 image 2,128 patients, 2: 1,486, 3: 370, 4: 427, up to 92 |
| Lesion boxes | 10,019 (images with 0 / 1 / 2 / 3 lesions: 1,831 / 9,198 / 409 / 1); the stated 11,850 lesions is not equal and I did not reconcile it |
| Lesion crops with labels (`lesion` JSON) | 5,163 (trainval 4,338; test 825), equal to the stated curated subset; the folder holds 48 more crops (5,211), all in the test folder |
| Age, licence per image | empty in all records |
| Device name | empty in 6,103 images; named for the others |

Caption: Table 6. BUS-CoT counts (archive listing and JSON members). Modality field: ultrasound 6,159; empty 4,377; Doppler 528; "NoBreast" 331; elastography 44.

**Composition by datasource (the field `dataset` of each image).**

| Datasource inside BUS-CoT | Images | Patient ids | Benign / malignant (other) |
|---|---|---|---|
| Web data | 3,299 | 893 | 1,383 / 1,267 (548 none, 101 "gene") |
| TFUSL | 2,472 | 551 | 1,034 / 1,438 |
| BUS-BRA | 1,875 | 1,064 | 1,268 / 607 |
| PMC (open-access paper figures) | 1,641 | 831 | 145 / 343 (1,153 none) |
| TUHD | 886 | 276 | 384 / 480 (22 follow-up) |
| BUSI | 780 | 780 | 437 / 210 (133 negative) |
| UDIAT (field name BUDIAT) | 163 | 163 | 109 / 54 |
| Pattern figures | 109 | 99 | 43 / 47 (19 none) |
| Birads-ultrasound | 100 | 67 | 45 / 55 |
| ROCO (paper figures) | 72 | 72 | 8 / 13 (51 none) |
| STU-Hospital | 42 | 42 | none |

Caption: Table 7. BUS-CoT images by the datasource field (`BUS-Expert` JSON, n = 11,439). No patient id is shared between two datasources. In BUSI and UDIAT there is one patient id per image, so those ids are not patients. The BUS-BRA datasource inside BUS-CoT keeps the 1,064 cases of the original. BUS-BRA, BUSI and UDIAT are public sets that this project holds or lists, so their images are duplicates of other public sets.

**Histopathology categories.** The first-level category names of the `pathology_histology` field number 108 (benign group 51, malignant group 44, no group 11, "gene" group 6; 4 names appear in more than one group). The stated count is 99; I did not reconcile. Images with a pathology value: benign 4,856 (3,202 with a category, 1,654 without), malignant 4,514 (2,370 with, 2,144 without). Category sizes: 25 names have fewer than 10 images and 62 fewer than 50; the largest are fibroadenoma 1,047 images, invasive breast carcinoma of no special type 896 and cyst 387. In the 5,163 lesion crops: benign 2,694, malignant 2,469, 87 names, 32 with fewer than 10 lesions, 2,760 lesions with no category. Grouped counts for lesion types in [rule 9 (disease scope in stages) of DEC-168](../../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md) can be built from these fields; which types to open is the user's choice ([TASK-404](../../../backlog/tasks/task-404%20-%20Decide-epic-9-model-task-definition-and-disease-scope-outline-and-malignancy-score-in-one-model-or-two-stages-abscess-and-normal-as-side-classes-lesion-types-beyond-benign-and-malignant-DEC-168.md) (epic 9 model task and disease scope)).

**BI-RADS.** Per lesion report in `BUS-Expert` (n = 10,019 lesions): 2: 368; 3: 2,360; 4A: 1,859; 4B: 1,227; 4C: 865; 5: 357; missing 2,983. In the lesion crops (n = 5,163): 2: 277; 3: 1,920; 4A: 1,322; 4B: 871; 4C: 562; 5: 202; missing 9. No category 1 or 6. The 4A, 4B, 4C subdivisions differ from BUS-BRA's plain 4.

**Patient ids and splitting.** In the lesion crops, 0 of 2,555 patients have crops in both the trainval and the test split, so that split is by patient in effect (the paper says lesion level; [study](../../literature/epic9-breast-ultrasound-public-sets-benchmark-study.md), section B3). Patient ids are real only for the datasources inside BUS-CoT that carry them (the BUS-BRA datasource, and the others as far as their ids repeat); the BUSI and UDIAT datasources have one id per image.

**What waits for the user's ok to unpack (not asked again).** Nothing in the counts above needs the unpacking. What stays open: the image pixel content (never read by an agent), a check by perceptual hash that the BUS-BRA, BUSI and UDIAT datasources inside BUS-CoT equal the originals (needs images), and the 99 versus 108 category-name difference, which the JSON does not explain. The reasoning text was not read.

## Chinese report set, breast part

From [its record](../../../docs/datasets/public/chinese-us-reports-li2024.md) only: 8,086 breast images, 4,035 report numbers, no class label; report text not read ([point 5 of DEC-142](../../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md), the rule that agents do not read report text). No licence stated.

## Open questions for the user

1. Datasource grouping for BUS-CoT: treat the BUS-BRA, BUSI and UDIAT datasources inside BUS-CoT as copies and drop them from BUS-CoT, or keep BUS-CoT whole as one datasource group. Recommendation: drop them (2,818 images), since each is a public set already held or listed. Best alternative: keep BUS-CoT whole as one datasource group, which wins if the user wants BUS-CoT's own mixture tested as one unit. Cost to reverse: low, a filter on the `dataset` field.
2. Validation inside training for BUS-BRA: use the shipped test folds and make the validation by case (recommendation), or use the shipped `valid_k` flags (image level, leaks). Best alternative: the shipped flags, which win only if the result must match the set authors' published protocol. Cost to reverse: low, a flag column.
