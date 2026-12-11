# Epic 10 fingerprint match: the four public kidney sets against 261023_plain

[TASK-420](../../../backlog/tasks/task-420%20-%20Epic-10-fingerprint-match-kidney-images-of-261023-against-the-public-kidney-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-DEC-170-rule-5.md) (epic 10 fingerprint match of the public kidney sets),
[DEC-170](../../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md) (epic 10 mission, kidney findings on ultrasound; rule 5: match every public kidney image to the kidney images of 261023 and to the other public sets before any split, training run or benchmark; rule 6: a sealed external test set that 261023 must not hold),
[DEC-194](../../decisions/DEC-194-epic10-open-kidney-sealed-test-set-not-training.md) (Open Kidney is a sealed test set, never training; used for kidney outlines) and
[DEC-174](../../decisions/DEC-174-epic10-dhaka-download-open-kidney-registration.md) (Dhaka download and Open Kidney registration; Open Kidney stays on machine01). Method as in the epic 9 record
[public_match_e9.md](public_match_e9.md) ([TASK-402](../../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md), epic 9 fingerprint match) and the epic 6 record
[public_match_e6.md](public_match_e6.md) ([TASK-380](../../../backlog/tasks/task-380%20-%20Epic-6-fingerprint-match-of-the-four-epic-4-fatty-liver-public-sets-to-the-261023-images-and-datasources-np_md5_c3-exact-and-dHash-near-match-table-in-derived-for-the-epic-8-catalog-counts-record-DEC-161-rule-6.md), epic 6 fingerprint match). Aggregates only: no images, file names, folder names, paths inside data roots,
datasource ids or other identifiers; counts are shown as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md), small counts shown as they are). Exploratory count, no model, no split, no confidence
interval: all numbers are complete counts of the images involved. Datasource groups are anonymous ranks as in the epic 10 label record
[kidney_e10_counts.md](kidney_e10_counts.md) ([TASK-416](../../../backlog/tasks/task-416%20-%20Epic-10-kidney-count-on-261023-index-v2-five-findings-and-finding-free-kidneys-per-policy-and-datasource-group-pairs-of-findings-whole-group-folds-dataset-record-DEC-170.md), epic 10 kidney count): rank 1 is the largest of the kidney crops that carry a finding or are finding-free.

Computed on 2026-12-10 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md), plain style for local research) by `notebooks/data/e10-kidney-public-match.ipynb` in the code repo (branch `claude/dev01/data-t420-public-match`, commit d5fd5dde). Tables read (list approved with the task): the taskcrops table, the project fingerprint table of TASK-380 (reused, not rebuilt), the presence tables strict_v1 and loose_v1 on sample-label index v2 ([DEC-060](../../decisions/DEC-060-first-presence-policies-of-261023.md), first presence policies), the URI-CAD label files, the folder layout of the other three sets; public image bytes in memory only, three worker processes, nothing decoded to disk. Table written, new files in `261023_plain/derived/` ([DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md), a table once written is not changed): `public_kidney_image_match_v1_plain_df.pkl` and `.xlsx` (the public kidney image match table, 25,120 rows, 20 columns: the 14 columns of the epic 6 and epic 9 match tables, then public subset, public findings, public height and width, number of kidney samples of the match, and whether the matched 261023 image is a kidney image). It was written once, by the second run of the notebook; the first run, with the write switched off, gave the same counts.

**Result.** Datasource group 7 of 261023 (one datasource, 494 images) is a copy of 494 of the 514 distinct Open Kidney images (96.1%); 20 distinct images (3.9%; 22 of the 534 files) match no 261023 image. Group 1, the largest stone group (half of the stone crops), matches none of the four public sets. The stone set, URI-CAD and the Dhaka set have no exact (equal decoded pixels) copy in 261023, which does not prove independence (see Facts (a)).

## Method

- **Fingerprints** (same code as epic 2 dedup, `sonoai.scraping.roboflow`): `np_md5_c3` is the hash of the decoded pixels; the dHash is a 64-bit difference hash, as stored and with the EXIF orientation applied. **Exact**: equal `np_md5_c3`. **Near**: a dHash within Hamming distance 4, the smallest of four distances kept. The epic 6 and epic 9 matches use the same distance 4 (they agree), so it is kept. A public image is **exact** if any 261023 image is exact, **near only** if it has near matches and no exact one, **none** otherwise. The matching code (`match_public`, `pairs`) is a copy of the epic 9 notebook cell, unchanged. The exact match on the original `np_md5_c3` column gives the same result as on the current hash (512 of 512 exact files).
- **Public images read** (n = 25,023 files, undecodable 0): stone / no-stone set 9,416 (4,414 normal, 5,002 stone; 8,376 distinct pixel hashes); URI-CAD 1,985 (one per case; 1,985 distinct); Dhaka abdominal organ set 13,088 files in six folders (6,151 distinct; 1,414 files in kidney folders, 741 distinct); Open Kidney 534 files (514 distinct). Masks are left out. Classes: stone set from its two folders; URI-CAD from its label files (global diagnosis, finding codes 1 to 9 of the local boxes; code 1 is stone as inferred in [uri-cad-kidney](../../../docs/datasets/public/uri-cad-kidney.md)); Dhaka from the folder names (kidney folder, other organ, or no organ given); Open Kidney has no class.
- **261023 side**: 29,320 images (one image is one `np_md5_c3_current`), 31,104 samples (a sample is one image hash plus crop box), 143,152 taskcrops rows. A **kidney sample** (here, and in the Reading) is a positive `kidney` row or a finding crop (a positive state for any of the five findings), loose_v1 on index v2: 10,812 samples, on **10,631 kidney images** (an image hash can carry several crop boxes) and 78,708 taskcrops rows (several labeling tasks per sample), in 48 datasource groups (all 48 groups of TASK-416; the finding-or-finding-free count there is 9,820 crops). The 10,812 differ from the 10,980 kidney crops of [kidney_e10_counts_after_dec196.md](kidney_e10_counts_after_dec196.md) ([TASK-485](../../../backlog/tasks/task-485%20-%20Epic-10-kidney-count-after-DEC-192-and-DEC-196-findings-closed-negatives-and-crops-with-an-unknown-finding-per-datasource-group-findings-alone-whole-group-folds-again-dataset-record.md), epic 10 kidney count after [DEC-196](../../decisions/DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md)) by definition, not by a different table: there a kidney crop is a crop where some labeling task gives the kidney or one of the five findings (a task answer "given", before any presence policy), without the crops set aside for quality; here a kidney sample is a crop that the loose_v1 presence table (the presence policy of DEC-060) holds as kidney positive or finding positive. So 168 more crops count there. The two notebooks were compared on the definitions; the 168 were not split into causes. **Non-kidney images**: the other 18,689 images. Checks against TASK-416: stone positive crops 1,903 (loose_v1) and 1,903 (strict_v1); 48 groups. A datasource group joins datasources that share an image hash ([DEC-154](../../decisions/DEC-154-epic8-data-model.md), epic 8 data model, point 8 rule 4 and [DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md) rule 2), so an image has one group.
- **Terms**: *public set*, *public image match table* and *project fingerprint table* as in the epic 6 and epic 9 records (proposals T380-1, T380-2, T208-1); the match table of this record is the *public kidney image match table* (proposed term T420-1, same columns as T402-1, public breast image match table, plus six trailing columns).

## Table 1: public images matched to the kidney images of 261023

| Public set | Subset or class | Files | Exact | Near only | None |
|---|---|---|---|---|---|
| Stone set | normal | 4,414 | 0 | 10 | 4,404 |
| Stone set | stone | 5,002 | 0 | 4 | 4,998 |
| URI-CAD | healthy | 450 | 0 | 1 | 449 |
| URI-CAD | pathological | 1,535 | 0 | 1 | 1,534 |
| URI-CAD | finding code 1 (stone), 87 images | 87 | 0 | 0 | 87 |
| URI-CAD | finding code 2 (simple cyst, inferred) | 595 | 0 | 0 | 595 |
| URI-CAD | finding code 3 (complicated cyst, inferred) | 79 | 0 | 0 | 79 |
| URI-CAD | finding code 4 (pyramid, inferred) | 161 | 0 | 0 | 161 |
| URI-CAD | finding code 5 (angiomyolipoma, inferred) | 33 | 0 | 0 | 33 |
| URI-CAD | finding code 6 (solid renal mass, inferred) | 11 | 0 | 0 | 11 |
| URI-CAD | finding code 8 (cortex thinning, inferred) | 102 | 0 | 0 | 102 |
| URI-CAD | finding code 9 (cortex eschar, inferred) | 38 | 0 | 0 | 38 |
| URI-CAD | finding code 7 (hydronephrosis, inferred), 469 images | 469 | 0 | 1 | 468 |
| Dhaka | kidney folders (all three) | 1,414 | 0 | 0 | 1,414 |
| Dhaka | other organ folders | 5,615 | 0 | 9 | 5,606 |
| Dhaka | folders with no organ given | 6,059 | 0 | 12 | 6,047 |
| Open Kidney | no class | 534 | 478 | 4 | 52 |

Caption: public images (n = 25,023 files) by match to the 10,631 kidney images of 261023: exact (equal pixel hash), near only (dHash within distance 4, no exact kidney match), none. Totals per set: stone set 0 exact, 14 near only, 9,402 none; URI-CAD 0, 2, 1,983; Dhaka 0, 21, 13,067; Open Kidney 478, 4, 52. The Open Kidney row counts matches to kidney images only (478 files); against all 261023 images 512 files match exactly (Table 5). For Open Kidney, "near only" are 4 files that are exact to a non-kidney image and near to a kidney image. Of the 514 distinct Open Kidney images, 494 are exact to a 261023 image and 464 of them to a kidney image (see Table 3). URI-CAD finding rows overlap (an image can hold several findings).

**Matches to the non-kidney images of 261023** (public images with no kidney match; one line per set): stone set 0 exact, 39 near only, of 9,402; URI-CAD 0 exact, 11 near only, of 1,983; Dhaka 0 exact, 17 near only, of 13,067; Open Kidney 30 exact, 0 near only, of 52 (22 files match no 261023 image at all). Over all 261023 images, exact matches are 512 files, all Open Kidney (494 distinct images); no stone set, URI-CAD or Dhaka image is exact to any 261023 image.

## Table 2: near pairs by Hamming distance, and how far they are evidence

| Public set | Pairs at distance 2 | at 3 | at 4 | Near-only public images | Near-only pairs | Public images with one candidate | Pairs with equal image size |
|---|---|---|---|---|---|---|---|
| Stone set | 0 | 5 | 13 | 14 | 18 | 13 | 0 |
| URI-CAD | 0 | 0 | 4 | 2 | 4 | 0 | 0 |
| Dhaka | 0 | 4 | 25 | 21 | 29 | 16 | 0 |
| Open Kidney | 2 | 5 | 21 | 4 | 4 | 4 | 4 |

Caption: pairs of a public image and a kidney image of 261023 with different pixel hashes whose dHash is within distance 4 (n = 79 pairs; no pair at distance 0 or 1). The distance columns count all 79 pairs, including the Open Kidney files that are also exact to another image. The last four columns count the 55 pairs of the 41 near-only public images (distance 3: 10 pairs, distance 4: 45).

Near matches are **candidates, not proven copies**, and the evidence is weak. (1) No near-only pair is closer than distance 3 of 64 bits. (2) The distance is not specific on these sets: inside the sets themselves, 7,418 of the 9,416 stone-set images (78.8%) and 1,490 of 1,985 URI-CAD images (75.1%) have another image with a different pixel hash within distance 4. (3) Size does not help for three sets: the stone set is a processed 512 by 512 copy and no near pair has equal size (0 of 55); only Open Kidney near pairs (4 of 4) have equal size. (4) Candidates are mostly single (33 of 41 public images have one candidate) but spread over few 261023 groups: the stone-set candidates lie in 4 groups, the Dhaka ones in 3, URI-CAD's in 3, Open Kidney's in 1 (its copy group, Table 3). Only the 4 Open Kidney near-only images have a second kind of evidence (equal image size, in the group that is a copy of Open Kidney); the other 37 have none, so none is claimed as a copy. The image check that would settle them is left out by the rules.

## Table 3: origin of each kidney datasource group (48 groups, 10,631 kidney images)

| Public set | Match | 0% matched | under 10% | 10 to 90% | over 90% | Kidney images matched |
|---|---|---|---|---|---|---|
| Stone set | exact | 48 | 0 | 0 | 0 | 0 |
| Stone set | exact and near | 44 | 4 | 0 | 0 | 11 |
| URI-CAD | exact | 48 | 0 | 0 | 0 | 0 |
| URI-CAD | exact and near | 45 | 3 | 0 | 0 | 4 |
| Dhaka | exact | 48 | 0 | 0 | 0 | 0 |
| Dhaka | exact and near | 45 | 2 | 1 | 0 | 15 |
| Open Kidney | exact | 47 | 0 | 0 | 1 | 464 |
| Open Kidney | exact and near | 47 | 0 | 0 | 1 | 464 |
| Any of the four | exact | 47 | 0 | 0 | 1 | 464 |
| Any of the four | exact and near | 40 | 6 | 1 | 1 | 491 |

Caption: number of kidney datasource groups by the share of their kidney images that match a public set (bins: 0%; above 0 and under 10%; 10 to 90% inclusive; over 90%). n = 48 groups. The one group with 10 to 90% is a small group (6 kidney images, 1 near to Dhaka, 16.7%). The groups with under 10% have 0.9 to 4.6% of their images near to a public set, as candidates only.

**Group 7 is a copy of Open Kidney.** It has one datasource, 494 images, 494 samples, 464 kidney samples; all 494 images are exact to Open Kidney (494 of 514 distinct Open Kidney images, 96.1%; 512 of 534 files). Its 261023 labels (loose_v1): 464 kidney outlines, 376 finding-free kidneys, and finding crops stone 18, nephritis 36, hydronephrosis 28, cyst 8, carcinoma 4. No Open Kidney image is exact to a 261023 image outside group 7.

**The datasource group that holds half of the stone crops is not a copy of any of the four public sets.** It is group 1: one datasource, 952 of the 1,903 stone crops (50.0%; strict_v1 also 952 of 1,903), 1,856 kidney images and kidney samples (515 finding-free), 1,873 images in all. Matches to the stone set, URI-CAD, Dhaka and Open Kidney, exact and near: 0 images, 0 samples, 0 stone crops (0.0% each). Across all groups, 18 of the 1,903 stone crops (0.9%) match a public image, all exact to Open Kidney (group 7); 0 stone crops match the stone set, URI-CAD or Dhaka, exact or near.

## Table 4: public sets against each other, and copies inside each set

| Pair (A in B) | Exact | Near only | Reverse exact | Reverse near only |
|---|---|---|---|---|
| Stone set and Dhaka | 0 | 18 | 0 | 15 |
| Dhaka kidney folders and each other set | 0 | 0 | 0 | 0 |
| All other pairs (stone set, URI-CAD, Open Kidney; URI-CAD and Dhaka; Dhaka and Open Kidney) | 0 | 0 | 0 | 0 |

| Public set | Files | Distinct pixel hashes | Files sharing a hash | Hashes on 2 or more files | Surplus copies | Largest copy set | Files with a near neighbour only |
|---|---|---|---|---|---|---|---|
| Stone set | 9,416 | 8,376 | 1,947 | 907 | 1,040 | 8 | 7,418 |
| URI-CAD | 1,985 | 1,985 | 0 | 0 | 0 | 1 | 1,490 |
| Dhaka, all | 13,088 | 6,151 | 10,419 | 3,482 | 6,937 | 16 | 123 |
| Dhaka, kidney folders | 1,414 | 741 | 1,219 | 546 | 673 | 8 | 10 |
| Open Kidney | 534 | 514 | 30 | 10 | 20 | 3 | 31 |

Caption: overlap among the four public sets (stone set against Dhaka: 18 stone-set images are near, not exact, to Dhaka images; 15 Dhaka images near to stone-set images) and repeats inside each set (n as in the second column). "Files with a near neighbour only": no exact copy, but another image with a different hash within distance 4 (see the specificity note under Table 2). In Dhaka, 3,136 hashes (9,671 files) occur in two or more of its six folders; 459 of the 741 distinct kidney-folder images occur in two or more folders. Open Kidney: the 10 images in 3 files each are the repeats the authors put in. The stone set has no hash in both classes.

## Table 5: the two sealed sets

| Sealed set | Files | Exact to 261023 | Near only to 261023 | Exact or near to another public set | To leave out, exact | To leave out, near only |
|---|---|---|---|---|---|---|
| URI-CAD | 1,985 | 0 | 13 (2 kidney, 11 other images) | 0 | 0 | 13 (0.7%) |
| Open Kidney | 534 | 512 (494 distinct images; 478 files exact to kidney images) | 0 | 0 | 512 (95.9%) | 0 |

Caption: URI-CAD (the sealed external test set, [DEC-170](../../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md) rule 6) and Open Kidney (a sealed kidney outline test set, [DEC-194](../../decisions/DEC-194-epic10-open-kidney-sealed-test-set-not-training.md)) against 261023 (kidney and other images) and the other three public sets; counts are what would be left out, stated as a fact, not a decision. **URI-CAD is free of exact copies** of 261023 and of the other three sets, and free of near matches to the other three sets; 13 of its images have a near candidate in 261023 (within distance 4, candidates only; the two to kidney images are in Table 2). **Open Kidney is not free**: 512 of its files (494 distinct images) are exact copies of images of 261023, all in group 7; the other 22 files (20 distinct images, 3.9%) match no 261023 image; it is free of matches to the other three public sets. "Free of exact copies" means no equal decoded pixels: a resized or re-encoded copy is seen only by the dHash, whose evidence is weak here (Table 2), so the zeros for URI-CAD do not prove independence.

## Table 6: stone label of a public image against the matched 261023 crop

| Public set | Public label | 261023 crops (near pairs) with stone positive | negative | unknown |
|---|---|---|---|---|
| Stone set | stone (4 images, 8 pairs) | 0 | 8 | 0 |
| Stone set | normal (10 images, 10 pairs) | 0 | 10 | 0 |
| URI-CAD | no stone code (2 images, 4 pairs) | 0 | 4 | 0 |

Caption: loose_v1 stone state of the 261023 crops on the near-only candidates of the stone set and URI-CAD (n = 22 pairs, 16 public images). There is no exact pair for these two sets, so no agreement table on exact copies exists. All 22 crops are stone negative; the 4 stone-set images labelled stone sit against 8 negative crops; if they were copies this would be 4 disagreements, but the pairs are only candidates. The numbers are too small and the pairs too uncertain for an agreement statistic.

## Reading

- **Facts.** (a) Group 7 (494 images, one datasource group) is a copy of 494 of the 514 distinct Open Kidney images; 20 distinct images (3.9%; 22 of 534 files) match no 261023 image. (b) Three of the four public sets (stone set 9,416 files, URI-CAD 1,985, Dhaka 13,088) have no exact copy in 261023 at all, kidney or other. "No exact copy" means equal decoded pixels: a resized or re-encoded copy (the stone set is stored at 512 by 512) is seen only by the dHash, whose evidence is weak here (Table 2), so these zeros do not prove independence.  (c) The largest stone group (half of the stone crops) matches none of the four sets. (d) Near candidates exist (41 public images, 55 pairs, distance 3 or 4) but the distance does not separate copies from similar images here. (e) The four public sets do not share exact images with each other; the stone set and Dhaka share 18 and 15 near candidates. (f) Copies inside a set are large: stone set 1,040 surplus files, Dhaka 6,937 (kidney folders 673), Open Kidney 20 by design.
- **Open Kidney in the epic 1 sample files** (tables read in a follow-up: the epic 1 (upper-abdomen anatomy) sample files v3 and v4 in `261023_plain/derived/`, [anatomy_e1_split_v4.md](anatomy_e1_split_v4.md), and the match table). 466 of the 494 images of group 7 are in the sample files v3 and v4, all 466 in the test split, 463 of them with a kidney outline by our labelers (loose_v1); the other 28 are in neither file. One further 261023 image is near to an Open Kidney image; its sample is in train, in another group. [DEC-193](../../decisions/DEC-193-epic1-public-hold-out-aul-group-to-test-sample-file-v4-retrain.md) (epic 1 public hold-out) rule 8 states "Open Kidney (no copy in 261023)"; this match contradicts that statement. No epic 1 run trained on these images (the six runs of [EXP-005](../../experiments/EXP-005-epic1-six-recipes-seed0.md) used v3, where they are test).
- **What this bears on.** It bears on rule 6 of DEC-170 (the sealed external test set): URI-CAD stays sealed from 261023 by exact copies, with 13 near candidates. It bears on [DEC-194](../../decisions/DEC-194-epic10-open-kidney-sealed-test-set-not-training.md) (Open Kidney is a sealed kidney outline test set): its point 4 (a shared image is reported and left out of the score) applies to 494 distinct images, so 20 would be left to score; its point 5 (a model that saw the set is not scored on it) applies to any model trained on group 7. Nothing is decided here. It bears on a model trained on 261023 and tested on the stone set (no overlap found) and on duplicate removal inside the stone set and Dhaka before any split.
- **Open questions for [TASK-424](../../../backlog/tasks/task-424%20-%20Decide-epic-10-dataset-preparation-and-splitting-public-sets-admitted-for-training-folds-over-whole-datasource-groups-the-largest-stone-group-open-and-closed-negatives-where-a-mixed-pool-is-stored-DEC-170.md) (dataset preparation and splitting), not decided here:** (1) whether group 7 stays in training and which Open Kidney images are left out of the test (512 files, 494 distinct) or the reverse; (2) whether near candidates (41 images) are left out, kept or checked, and by which rule; (3) which public set is admitted and whether copies inside the stone set (1,040 surplus) and Dhaka (6,937) are dropped to one image per hash; (4) folds over whole datasource groups with the stone group (group 1, half of the stone crops) and the Open Kidney copy (group 7) treated as units; (5) how the finding crops of group 7 (stone 18, nephritis 36, hydronephrosis 28, cyst 8, carcinoma 4) are counted in a test that includes Open Kidney.

Reporting checklists (CLAIM, STARD): not applicable, no model is trained or evaluated.
