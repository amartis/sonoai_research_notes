# Epic 9 counts per datasource inside the public set BUS-CoT (usable images with mask and class, lesion types against the 100-lesion gate)

[TASK-431 (epic 9 count per datasource inside BUS-CoT)](../../../backlog/tasks/task-431%20-%20Epic-9-count-per-datasource-inside-the-public-set-BUS-CoT-usable-images-with-mask-and-class-after-dropping-the-copies-lesion-types-against-the-100-lesion-gate-DEC-172-rule-4-DEC-171-rule-8.md) for [DEC-172](../../decisions/DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md) (epic 9: no questions to the labeler, disagreements unknown, answers to the seven research questions; rule 4 drops the copies, rule 6 says to count what stage 1 uses) and [DEC-171](../../decisions/DEC-171-epic9-model-task-definition-disease-scope.md) (epic 9 model task definition and disease scope; rule 8 opens lesion types only when a lesion type has at least 100 lesions in each of at least two datasource groups). Date: 2026-12-04. Agent: `dev02/data-t431-buscot-counts`. Base counts: [epic 9 inventory](breast_e9_inventory.md) ([TASK-401](../../../backlog/tasks/task-401%20-%20Epic-9-inventory-of-the-downloaded-public-breast-sets-images-patients-classes-BI-RADS-masks-and-reference-standard-from-each-sets-own-metadata-files-BUS-BRA-id-per-patient-or-per-image-BUS-CoT-categories-after-unpacking-DEC-168.md), section BUS-CoT).

**Status: descriptive counts of the whole public set (no sample, so no confidence intervals); nothing is decided here.** Source: the annotation member and the member list of the archive of BUS-CoT, read in memory with `zipfile`. Nothing extracted, no image opened, the reasoning text not read, no table written. Counts of 1 to 4 are written "<5".

**Terms.** A *public set* is a collection published by others and kept apart from the project datasets; a *datasource* is one origin of images (a hospital, a web crawl, a paper source); a *datasource group* is the datasources that share an image, held together in a split ([glossary](../../../docs/glossary/global-glossary.md)). BUS-CoT is a public breast ultrasound set (11,439 images) that is itself a mixture of 11 datasources; BUS-BRA is a public breast ultrasound set (1,875 images, Brazil), BUSI a public breast ultrasound set (780 images, Egypt), UDIAT a public breast ultrasound set from a Spanish hospital (163 images). Inside BUS-CoT, TFUSL, TUHD, Web data, ROCO, PMC, PatternFigures, Birads-ultrasound and STU-Hospital are datasource names (the field `dataset`); BUSBRA, BUSI and BUDIAT are the copies of BUS-BRA, BUSI and UDIAT. *Stage 1* is the epic 9 first model (outline and malignancy score, benign or malignant; rule 1 of DEC-171).

## Answer

1. **No lesion type reaches 100 lesions in each of at least two datasources.** After dropping the three copied datasources, the largest named type is cyst with 160 lesions, 156 of them in the TUHD datasource and fewer than 5 elsewhere; fibroadenoma has 69 (TUHD only). The only label with at least 100 lesions in two datasources (TFUSL and TUHD) is "no type given" (benign 1,190, malignant 1,804 lesions), which is the absence of a type, not a type. So rule 8 of DEC-171 (a lesion type is opened only with at least 100 lesions in each of at least two datasource groups) stays closed on BUS-CoT. The answer holds under both choices of "usable" below.
2. **Usable images with a mask and a class benign or malignant: 5,205 (of 8,621 images in the 8 remaining datasources), 5,436 lesion masks.** TFUSL (2,397), Web data (2,113) and TUHD (677) hold all but 18 of them; ROCO holds 18, the other 4 remaining datasources hold 0.
3. **Of the 5,205 usable images, 2,113 + 18 = 2,131 (41%) come from web and paper-figure datasources** (training-only at most, by rule 4 of DEC-172: the copies are dropped and web and paper-figure datasources are used for training at most). The non-figure datasources give 3,074 usable images (TFUSL 2,397, TUHD 677).

## Table 1. Per remaining datasource (main choice)

| Datasource inside BUS-CoT | Images | Patient ids | Not B-mode (dropped) | No mask (dropped) | No class benign or malignant (dropped) | Usable images | Usable benign / malignant | Patient ids of usable | Lesion masks of usable | Usable images with 2 masks |
|---|---|---|---|---|---|---|---|---|---|---|
| TFUSL | 2,472 | 551 | 74 | <5 | 0 | 2,397 | 1,016 / 1,381 | 547 | 2,515 | 118 |
| Web data (web figures, training-only at most) | 3,299 | 893 | 625 | 0 | 561 | 2,113 | 1,107 / 1,006 | 754 | 2,197 | 84 |
| TUHD | 886 | 276 | 192 | 0 | 17 | 677 | 325 / 352 | 269 | 704 | 27 |
| PMC (paper figures, training-only at most) | 1,641 | 831 | 0 | 1,641 | 0 | 0 | 0 / 0 | 0 | 0 | 0 |
| PatternFigures (figures, training-only at most) | 109 | 99 | 0 | 109 | 0 | 0 | 0 / 0 | 0 | 0 | 0 |
| Birads-ultrasound | 100 | 67 | 0 | 100 | 0 | 0 | 0 / 0 | 0 | 0 | 0 |
| ROCO (paper figures, training-only at most) | 72 | 72 | 5 | <5 | 48 | 18 | 8 / 10 | 18 | 20 | <5 |
| STU-Hospital | 42 | 42 | 0 | 0 | 42 | 0 | 0 / 0 | 0 | 0 | 0 |
| **Total of the 8** | **8,621** | | 896 | 1,852 | 668 | **5,205** | 2,456 / 2,749 | | 5,436 | 229 or more (ROCO <5) |
| Dropped copies, for reference: BUSBRA 1,875, BUSI 780, UDIAT (field name BUDIAT) 163 | 2,818 | | | | | not counted | | | | |

Caption: Table 1. Images per datasource inside BUS-CoT (n = 11,439; 2,818 dropped as copies of BUS-BRA, BUSI and UDIAT by rule 4 of DEC-172, the match is the fingerprint match of [TASK-402](../261023/public_match_e9.md) (epic 9 match of public sets against 261023); 8,621 remain). The drop columns are applied in order (not B-mode, then no mask, then no class), so each image is counted once. "Patient ids" are the ids of the field, not always patients (in the figure datasources one id per image or per figure). Patient ids do not repeat across datasources. The Birads-ultrasound datasource has no lesion mask at all, the PMC and PatternFigures datasources none, and STU-Hospital has no class.

## Table 2. Lesion types of the usable lesions, per datasource

A lesion is a lesion mask (Assumption 3). The type is the first-level name of the `subtype` field of the image, the group (benign or malignant) is the `pathology` field of the image (Assumption 4). Types with fewer than 60 lesions, in all datasources, are not listed here (74 type names in all, including no type; the others are in 1 or 2 datasources, most only in Web data).

| Group | Lesion type | Lesions in all | By datasource (5 or more) | Datasources with 100 or more |
|---|---|---|---|---|
| Benign | no type given | 1,190 | TFUSL 1,069; TUHD 121 | 2 |
| Benign | cyst | 160 | TUHD 156 | 1 |
| Benign | adenoma | 73 | Web data 73 | 0 |
| Benign | fibroadenoma | 69 | TUHD 69 | 0 |
| Benign | microglandular adenosis | 68 | Web data 68 | 0 |
| Malignant | no type given | 1,804 | TFUSL 1,446; TUHD 358 | 2 |
| Malignant | metaplastic carcinoma | 70 | Web data 70 | 0 |

Caption: Table 2. Lesions (masks) of the 5,205 usable images by group and type (n = 5,436 lesions). The two "no type given" rows are not a type. In TFUSL all 2,515 lesions have no type given; in TUHD 479 of 704 have none; in Web data and ROCO all lesions have a type. Largest named type in Web data: 73 lesions. <5 usable images (Web data <5, ROCO <5) carry more than one type name; their lesions fall below 60 and are not listed.

## Table 3. Images with more than one lesion mask

Usable images with 2 masks (no usable image has 3): TFUSL 118, Web data 84, TUHD 27, ROCO <5; total 229 plus ROCO's <5 (about 4.4% of 5,205). Over all images of the datasource, with a mask or not: no image has more than 2 masks, and the images with 3 lesion boxes have no mask.

## Sensitivity: B-mode only when the modality field says ultrasound

The modality field is empty in 4,377 of 11,439 images. The main choice keeps the empty ones. If only images marked ultrasound are kept: usable 4,050 images (TFUSL 2,364, Web data 1,382, TUHD 288, ROCO 16; 4,236 masks), of which non-figure 2,652. The Birads-ultrasound datasource is wholly dropped as not B-mode. The gate answer does not change: no named type reaches 100 lesions even in one datasource (cyst: TUHD 55).

## Assumptions (research choices, not set by the task)

1. **Usable image** = not marked Doppler, elastography or "NoBreast" in the modality field, has at least one lesion mask, and the pathology field is benign or malignant. Images with an empty modality field are kept (main choice; sensitivity above).
2. **Copies dropped by the datasource field** (BUSBRA, BUSI, BUDIAT), as rule 4 of DEC-172 states (drop the images that are copies of BUS-BRA, BUSI and UDIAT); the fingerprint match ([TASK-402](../261023/public_match_e9.md), the epic 9 fingerprint match of 261023 breast images against the public breast sets) found the BUSI and UDIAT parts in the public sets and the BUS-BRA part in BUS-BRA.
3. **A lesion is a lesion mask.** The inventory counted 10,019 lesion boxes; boxes without a mask (154 images) are not lesions here. The lesion total per image is the number of masks.
4. **The type and the group are image-level fields** (one `subtype`, one `pathology` per image), so in an image with 2 masks both get the same type; a lesion-level type exists only for the 5,163 lesion crops, which are not used here.
5. **The gate here is a count per datasource, not per datasource group** (rule 8 of DEC-171, the epic 9 lesion-type gate, counts groups); groups with other public sets are not tested.
6. **Type names are used as written** (no merging of names across datasources, no mapping of web-figure names).

## Open

The stated 99 category names versus the 108 (74 here after the filters) are not reconciled; the reasoning text was not read. Stage 1 does not use the type names (rule 6 of DEC-172: the counts that do not reconcile are no blocker, and what stage 1 uses is counted).
