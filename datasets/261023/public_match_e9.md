# Epic 9 fingerprint match: the five breast public sets against the breast images of 261023_plain

[TASK-402](../../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md) (epic 9 fingerprint match),
[DEC-168](../../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md) (epic 9 mission, breast ultrasound diagnosis;
rule 4: match every public breast image to the breast images of 261023 before any split, training run or benchmark;
rule 5: a sealed external test set that 261023 must not hold). Method as in the epic 6 record
[public_match_e6.md](public_match_e6.md) ([TASK-380](../../../backlog/tasks/task-380%20-%20Epic-6-fingerprint-match-of-the-four-epic-4-fatty-liver-public-sets-to-the-261023-images-and-datasources-np_md5_c3-exact-and-dHash-near-match-table-in-derived-for-the-epic-8-catalog-counts-record-DEC-161-rule-6.md), epic 6 fatty liver match). Aggregates only: no images, file names,
paths inside data roots, datasource ids or other identifiers; counts of 1 to 4 are shown as "<5". Exploratory count, no
model, no split, no confidence interval: all numbers are complete counts of the images involved.

Computed on 2026-12-04 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md), plain
style for local research) by `notebooks/data/e9-public-match.ipynb` (code repo, branch `claude/dev02/data-t402-breast-match`,
commit e392f59). Tables read (list approved with the task): the taskcrops table, the project fingerprint table
(T208-1, written by TASK-380, reused not rebuilt), the five public sets (image bytes in memory only; each public set's own
class table, and the BUS-CoT description file, in memory, for the class of each image). Table written, new files in
`261023_plain/derived/` ([DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md), a table once written is not
changed): `public_breast_image_match_v1_plain_df.pkl` and `.xlsx` (the public breast image match table, proposed term
T402-1; 16,043 rows, 14 columns). Nothing was decoded to disk; BUS-CoT was read from its archive in memory (not unpacked).

## Method

- **Fingerprints** (same code as the epic 2 dedup step): `np_md5_c3` is the hash of the decoded pixels; the dHash is a
  64-bit difference hash, as stored and with the EXIF orientation applied. **Exact**: equal `np_md5_c3`. **Near**: a dHash
  within Hamming distance 4, smallest of four distances kept (near image match, T371-1). A public image is **exact**
  if any breast image of 261023 is exact, **near only** if it has near matches but no exact one, **none** otherwise.
  `match_public` is a copy of the cell of the epic 6 notebook, unchanged.
- **Public images** (n = 15,289; undecodable: <5 BUS-CoT images): masks and crops are left out. BUS-BRA 1,875 images;
  BUSI (Kaggle copy) 780; BUSI_WHU 927; BrEaST 270 (256 case images and 14 further images of cases); BUS-CoT 11,437 of its original ("raw") images; its cropped copies and lesion crops (derived from those) are not fingerprinted. Class: from each
  set's own table (BUSI: from the folder name).
- **261023 breast side**: rows of labeling project 29 of the taskcrops table: 2,958 crops, 2,958 images, 2,958 samples
  (a sample is one image hash plus crop box, [DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md)
  rule 1), 8 datasources, 8 datasource groups (DEC-044 rule 2; the groups hold no non-breast row). The groups are numbered
  by anonymous rank, 1 = most samples (781, 722, 500, 261, 250, 228, 159, 57 samples). The exact match on the original
  `np_md5_c3` column gives the same result as on the current hash for every exact match (943 of 943 BUS-CoT, 780 of 780 BUSI).
  No public image is exact to a 261023 image outside the breast project.
- **Terms**: public set (T380-1), public image match table (T380-2, here T402-1), project fingerprint table (T208-1) in
  `docs/glossary/proposals.md`.

## Table 1: public images matched to breast images of 261023, per public set and class

| Public set | Class | Images | Exact | Near only | None |
|---|---|---|---|---|---|
| BUS-BRA | benign | 1,268 | 0 | 0 | 1,268 |
| BUS-BRA | malignant | 607 | 0 | 0 | 607 |
| BUSI | normal | 133 | 133 | 0 | 0 |
| BUSI | benign | 437 | 437 | 0 | 0 |
| BUSI | malignant | 210 | 210 | 0 | 0 |
| BUSI_WHU | benign | 560 | 0 | 0 | 560 |
| BUSI_WHU | malignant | 367 | 0 | 0 | 367 |
| BrEaST | normal | <5 | 0 | 0 | <5 |
| BrEaST | benign | 168 | 0 | 0 | 168 |
| BrEaST | malignant | 98 | 0 | 0 | 98 |
| BUS-CoT | Benign | 4,856 | 546 | 28 | 4,282 |
| BUS-CoT | Malignant | 4,512 | 264 | 133 | 4,115 |
| BUS-CoT | Negative | 133 | 133 | 0 | 0 |
| BUS-CoT | Follow up | 22 | 0 | 0 | 22 |
| BUS-CoT | Gene | 101 | 0 | 0 | 101 |
| BUS-CoT | no class given | 1,813 | 0 | <5 | >1,808 |

Caption: public breast images by match to the breast images of 261023 (n = 15,289 public images). Totals per set: BUS-BRA
1,875 none; BUSI 780 exact; BUSI_WHU 927 none; BrEaST 270 none; BUS-CoT 943 exact, 162 near only, 10,332 none. BUS-CoT
classes are the pathology field of its description file (as spelled there); "no class given" is an empty field.

**BUS-CoT by the sub-dataset field of its description file** (it states where each image came from; n = 11,437): the 943 exact
images are 780 of the 780 images labelled BUSI and 163 of the 163 labelled UDIAT (BUS-CoT field name BUDIAT; a public breast set not downloaded
here); BUS-CoT's 1,875 images labelled BUS-BRA hold the BUS-BRA images (exact match among public sets, Table 4) and none is in 261023.
The 162 near-only images are almost all (all but <5) in the TUHD part (886 images). The remaining parts (web data,
TFUSL, PMC, figure sets, others) have no match.

## Table 2: what the matches touch in the breast part of 261023 (n = 2,958 samples)

| Breast group (anonymous rank) | Samples | Exact: matched samples | Exact: matched to | Exact and near: matched samples |
|---|---|---|---|---|
| 1 | 781 | 0 | none | 0 |
| 2 | 722 | 722 (100%) | BUSI, BUS-CoT | 722 (100%) |
| 3 | 500 | 0 | none | 0 |
| 4 | 261 | 0 | none | 0 |
| 5 | 250 | 0 | none | 0 |
| 6 | 228 | 0 | none | 88 (38.6%), BUS-CoT |
| 7 | 159 | 159 (100%) | BUS-CoT (its UDIAT part) | 159 (100%) |
| 8 | 57 | 57 (100%) | BUSI, BUS-CoT | 57 (100%) |
| All | 2,958 | 938 (31.7%) | | 1,026 (34.7%) |

Caption: breast samples of 261023 matched to a public image, per datasource group (each group is one datasource here;
n = 8 groups). Exact and near adds the samples near to a public image. BUSI covers 779 samples (722 + 57; a few BUSI
images share a hash), BUS-CoT 938 on exact and 1,026 with near. BUS-BRA, BUSI_WHU and BrEaST match no sample, exact or near.
Three groups are copies (100% exact): two of BUSI (and so of the BUSI part of BUS-CoT), one of the UDIAT part of BUS-CoT. A fourth group has
38.6% of its samples near (candidates, see Table 3). Groups 1, 3, 4, 5 have no match with any of the five public sets.

## Table 3: near pairs (public image, breast image of 261023) by Hamming distance

| Public set | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| BUSI | 58 | 68 | 112 | 74 | 64 |
| BUS-CoT | 148 | 105 | 130 | 86 | 71 |
| BUS-BRA, BUSI_WHU, BrEaST | 0 | 0 | 0 | 0 | 0 |

Caption: pairs of a public image and a breast image of 261023 of different `np_md5_c3` whose dHash is within the distance
shown (n = 288 BUSI and 450 BUS-CoT public images with a near pair; the number of near 261023 images per such public image has
median 1, maximum 3, in both sets). The pair counts include public images that also match exact. Reading: on breast
images the near match is far more specific than on the epic 6 liver images (median 12 near images there), but distance 0 to 4
pairs between different pixel hashes still exist (same image resaved or scaled, or different images). Treat near matches as candidates to check, not as copies; exact is the safe copy criterion.

## Table 4: public sets against each other and inside each set

| Pair (A in B) | Exact | Near only | Reverse exact | Reverse near only |
|---|---|---|---|---|
| BUS-BRA in BUS-CoT | 1,875 | 0 | 1,875 | 0 |
| BUSI in BUS-CoT | 780 | 0 | 780 | <5 |
| BrEaST in BUS-CoT | 0 | <5 | 0 | 28 |
| BUS-BRA, BUSI, BUSI_WHU, BrEaST: the other six pairs | 0 | 0 | 0 | 0 |
| BUSI_WHU in BUS-CoT | 0 | 0 | 0 | 0 |

| Public set | Images | Distinct `np_md5_c3` | Images sharing a hash inside the set |
|---|---|---|---|
| BUS-BRA | 1,875 | 1,875 | 0 |
| BUSI | 780 | 779 | <5 |
| BUSI_WHU | 927 | 927 | 0 |
| BrEaST | 270 | 270 | 0 |
| BUS-CoT | 11,437 | 10,200 | 2,014 |

Caption: overlap among the five public sets (images of A with an exact or near-only match in B; n as in Table 1) and
repeats inside each set. BUS-CoT holds every BUS-BRA and BUSI image and no BUSI_WHU or BrEaST image as an exact copy; its
2,014 images sharing a hash include the repeats of web and figure images.

## Reading for DEC-168 rules 4 and 5

- **Unseen by 261023 (exact and near): BUS-BRA (1,875 images), BUSI_WHU (927) and BrEaST (270).** None of their images has
  an exact or near match in the 2,958 breast samples. So BrEaST, the proposed sealed external test set (rule 5), is not
  inside 261023 by this match. **Caveat**: <5 BrEaST images are near (not exact) to BUS-CoT images (28 BUS-CoT images near to
  BrEaST). If a model trains on BUS-CoT, BrEaST is not sealed from it by exact copies, and the <5 and 28 near candidates are to be
  checked; this match did not decide which BUS-CoT images they are. BUSI (780 of 780) is entirely inside 261023, in line with rule 5
  (BUSI is never a test set); BUS-CoT is 943 of 11,437 inside 261023 (all of BUSI and UDIAT).
- **Datasources (or public sets) that DEC-168 (epic 9 mission) rule 4 joins into one datasource group** (each public set is one datasource, 261023 breast groups are
  datasources): on exact matches, BUSI, BUS-CoT and BUS-BRA (BUS-CoT holds all its images) with 3 of the 8 breast datasources of 261023
  (ranks 2, 7, 8): 3 + 3 = 6 datasources in one datasource group, holding 938 breast samples (31.7% of the breast part).
  With near matches, the rank 6 group joins too (via BUS-CoT, 88 samples), and BrEaST joins through its near matches to BUS-CoT. Whether near matches join is the
  open point of the wider joining rule ([DEC-154](../../decisions/DEC-154-epic8-data-model.md) point 8 rule 4; term T371-3, "datasource group", proposed change);
  the exact-only join leaves BUSI_WHU and BrEaST as separate datasources, and groups 1, 3, 4, 5 of 261023 as separate groups.
- **Samples for which a public class follows from a match**: 938 breast samples by an exact match to BUSI or BUS-CoT
  (benign 544, malignant 262, normal or negative 133; <5 samples have conflicting classes between BUSI and BUS-CoT).
  **A reference standard follows for 0 samples** from a biopsy-proven public set: BUS-BRA (biopsy) and BrEaST (biopsy or
  follow-up) match no sample. The classes of the 938 are the labels of BUSI and BUS-CoT; their reference standard is not
  verified here (not checked against their papers).
- **Not decided here**: the near-match rule, the split and which public set is sealed (benchmark topic, [TASK-409](../../../backlog/tasks/task-409%20-%20Decide-epic-9-benchmark-the-sealed-external-set-and-its-download-published-results-under-matching-splits-open-weight-models-on-machine01-the-reader-line-from-BI-RADS-against-biopsy-the-BUSI-leak-report-DEC-168.md)), and what
  the exact-match sample classes are used for (dataset preparation topic, [TASK-405](../../../backlog/tasks/task-405%20-%20Decide-epic-9-dataset-preparation-and-splitting-public-sets-admitted-for-training-the-source-class-of-261023-as-a-table-joined-sources-leave-one-source-out-and-patient-grouping-duplicates-where-the-mixed-pool-is-stored-DEC-168.md)). The label of the matched 261023 samples is not read here.

Reporting checklists (CLAIM and STARD, for AI studies in medical imaging and for diagnostic accuracy studies): not applicable, no model is trained or evaluated.
