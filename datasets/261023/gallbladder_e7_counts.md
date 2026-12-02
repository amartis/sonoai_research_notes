# Epic 7 gallbladder labels on sample-label index v2 (261023_plain)

[TASK-340](../../../backlog/tasks/task-340%20-%20Epic-7-gallbladder-count-on-261023-polyp-stone-tumor-and-cholecystitis-positives-and-negatives-per-policy-datasource-group-and-labeling-project-overlaps-of-the-four-negatives-with-the-gallbladder-visible-dataset-record-DEC-144.md)
(epic 7 gallbladder count), [DEC-144](../../decisions/DEC-144-epic7-mission-gallbladder-diseases.md)
(epic 7 mission, gallbladder diseases), [DIS-079](../../discussions/DIS-079-epic7-gallbladder-diseases-mission-output-models-topics.md)
(epic 7 mission discussion). Exploratory. Aggregates only; no images, file names, group ids or
other identifiers; counts 1 to 4 are shown as "<5".

Computed on 2026-12-02 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md),
plain style for local research), in memory, from the code repo's `master` at commit d0060e0. Read
(table list approved by the user on 2026-12-01): `images/taskcrops_df.pkl` and the presence tables of
policies strict_v1 and loose_v1 on index v2. No table was written.

Reporting checklists (CLAIM, STARD): not applicable. This is a count of labels: no model is trained or
evaluated, no split is made.

## Method

- **Sample**: an image hash plus a crop box ([DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md),
  whose rules 1 and 2 define the sample and the datasource group); its datasource group from `sonoai.data.sample_sets.build_samples`.
- **States**: positive (`positive` and `positive_grade_mismatch`), negative, or unknown (the sample has
  no row for the label) as the presence policy gives them ([sample_label_presence](sample_label_presence.md)).
  A positive "with a polygon" has `has_polygon` true (a pixel target exists).
- **Labeling project of a positive**: the projects of the labeling tasks in the row's basis (all basis
  ids were found in `taskcrops_df`). A positive with basis tasks in two projects counts in both.
- **Gallbladder visible**: the sample is positive for the organ label `gallbladder` under the same
  policy. A sample with no `gallbladder` row counts as not visible, so this is a lower bound.
- **Test split simulation**: the universe is the samples with a known state for at least one of the
  four labels. 2,000 random orders of the datasource groups; whole groups are added until the test part
  holds at least 15% of the universe (as [DEC-108](../../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md),
  epic 3 split); positives and negatives in the test part are counted. Seed 0. It is a reading of how
  the groups spread the labels, not a split proposal.

## Results

### Counts per label

| Label | Positives | with a polygon | Negatives | Negatives, gallbladder visible | Groups with a positive | Groups with ≥20 positives | Largest group's share of positives | Groups with a negative |
|---|---|---|---|---|---|---|---|---|
| `gallbladder_polyp` | 248 | 247 | 3,074 | 1,736 | 29 | 3 | 0.33 | 38 |
| `gallbladder_stone` | 299 | 298 | 13,980 | 1,700 | 15 | 3 | 0.33 | 54 |
| `gallbladder_tumor` | 133 | 132 | 2,829 | 1,964 | 16 | 1 | 0.59 | 39 |
| `cholecystitis` | 860 | 857 | 1,012 | 991 | 34 | 13 | 0.25 | 30 |

Table 1. The four epic 7 labels under strict_v1 on index v2 (samples). Against index v1 (DIS-079
Table 1: 244, 293, 126, 808 positives; 2,901, 12,729, 2,667, 982 negatives) index v2 has 2% to 6% more
positives and 3% to 10% more negatives. Choice-only positives are <5 per label; no positive is a grade
mismatch.

| Label | Positives | Negatives | Negatives, gallbladder visible |
|---|---|---|---|
| `gallbladder_polyp` | 249 | 6,341 | 2,011 |
| `gallbladder_stone` | 300 | 17,324 | 1,987 |
| `gallbladder_tumor` | 133 | 6,100 | 2,244 |
| `cholecystitis` | 862 | 4,266 | 1,257 |

Table 2. The same under loose_v1. Positives barely change (+0 to +2); loose_v1 adds negatives, mostly
on samples with no gallbladder positive (cholecystitis: +3,254 negatives, +266 with the gallbladder
visible). Groups per label are the same as in Table 1.

### Positives per labeling project

| Label | Positives per labeling project (strict_v1) |
|---|---|
| `gallbladder_polyp` | project 26: 145; 15: 69; 35: 34; 38: 33 |
| `gallbladder_stone` | project 35: 172; 38: 171; 14: 125; 7: <5; 19: <5 |
| `gallbladder_tumor` | project 28: 116; 32: 15; 35: <5; 38: <5 |
| `cholecystitis` | project 27: 649; 35: 211; 38: 208 |

Table 3. Positives per labeling project (a positive drawn in two projects counts in both). Tumor
comes 87% from one project (116 of 133); cholecystitis 75% (649 of 860).

### Overlaps

| Set of positives (strict_v1) | Samples |
|---|---|
| any spot label only (no cholecystitis) | 322 |
| any spot label and cholecystitis | 286 |
| cholecystitis only (no spot label) | 574 |
| polyp only / stone only / tumor only | 186 / 277 / 79 |
| polyp + tumor | 44 |
| polyp + stone | 12 |
| polyp + stone + tumor | 6 |
| stone + tumor | <5 |

Table 4. Exact sets of positives per sample, strict_v1 (loose_v1 differs by at most 2 per row). Of the
spot-positive samples, 47% (286 of 608) are also cholecystitis positive.

| Positive for | polyp (pos / neg / unknown) | stone | tumor | cholecystitis |
|---|---|---|---|---|
| `gallbladder_polyp` (248) | - | 18 / 213 / 17 | 50 / 197 / <5 | 125 / 113 / 10 |
| `gallbladder_stone` (299) | 18 / 275 / 6 | - | 10 / 288 / <5 | 114 / 139 / 46 |
| `gallbladder_tumor` (133) | 50 / 63 / 20 | 10 / 89 / 34 | - | 102 / 13 / 18 |
| `cholecystitis` (860) | 125 / 685 / 50 | 114 / 677 / 69 | 102 / 745 / 13 | - |

Table 5. Known state of each column label on the samples positive for the row label, strict_v1.
77% of tumor positives (102 of 133) are also cholecystitis positive, and 38% (50 of 133) also polyp
positive. Unknown pairs are few (at most 26% of a row, tumor on stone).

### Negatives and side labels

- Samples negative for all three spot labels (all three known): 1,358 strict_v1 (1,310 with the
  gallbladder visible); 4,625 loose_v1 (1,589). Samples negative for every spot label they have a state
  for: 14,646 strict_v1, of which 1,539 with the gallbladder visible.
- Cholecystitis negatives that are spot positive: 250 (strict_v1). Cholecystitis positives negative
  for every known spot label: 572.
- Side labels on the positives: no adenoma or cancer choice and no wall sign falls on a positive of the
  four; size states do in few samples (contracted: polyp 5, stone 32, cholecystitis 15; dilated:
  cholecystitis 18, stone <5).

### Test part of 15% by whole groups

| Class | Test positives, median | 5th percentile | 95th percentile | Draws with fewer than 10 |
|---|---|---|---|---|
| any spot class | 81 | 8 | 273 | 6% |
| `gallbladder_polyp` | 39 | 2 | 121 | 12% |
| `gallbladder_stone` | 37 | 0 | 151 | 27% |
| `gallbladder_tumor` | 11 | 3 | 90 | 43% |
| `cholecystitis` | 132 | 24 | 360 | 0% |

Table 6. Positives in a random test part of at least 15% of 15,257 samples, by whole datasource groups
(55 groups; the largest holds 20% of the samples), 2,000 draws, strict_v1. Negatives in the test part:
any spot class, median 2,519 (5th percentile 2,119); cholecystitis, median 173 (5th percentile 4).
loose_v1 gives the same picture (tumor median 11; cholecystitis negatives median 806, 5th percentile 4).

### Pixel overlap of spot outlines (added 2026-12-02)

Asked by the user for the model task definition ([TASK-341](../../../backlog/tasks/task-341%20-%20Decide-epic-7-model-task-definition-spot-layer-form-and-the-pixel-two-spot-labels-share-cholecystitis-pixel-target-and-image-score-the-joint-models-two-layers-and-loss-weights-side-classes-targets-of-positives-without-a-polygon-DEC-144.md), epic 7 model task definition): do spot
outlines share pixels? Extra table read, approved by the user on 2026-12-02: `labels/polygons_df.pkl`
(read only). On each sample positive for two spot classes (strict_v1), the outlines of each class were
filled on a 400 by 400 grid in crop coordinates (code: `notebooks/data/gb-e7-outline-overlap-and-size.ipynb` in the code repo, TASK-340 branch), and the overlap is given as a share of the smaller
outline (a share is unchanged by the crop's aspect ratio).

| Pair | Samples | Both labels in one labeling task | Share 0 | (0, 0.5] | (0.5, 0.9] | above 0.9 | Median share |
|---|---|---|---|---|---|---|---|
| polyp and tumor | 50 | 0 | <5 | <5 | 21 | 25 | 0.90 |
| stone and tumor | 10 | 0 | <5 | <5 | 5 | <5 | 0.64 |
| polyp and stone | 18 | 0 | 11 | <5 | <5 | <5 | 0.00 |

Table 7. Overlap of spot outlines on samples positive for two spot classes, strict_v1. Every outline
was found. No pair comes from one labeling task: the two labels come from different tasks, so from
different labelings of the same image.

Reading: polyp and stone are almost always separate objects. Polyp and tumor are mostly **the same
lesion named differently by two labelings** (46 of 50 overlap by more than half); this is 38% of the
tumor positives (50 of 133). Stone and tumor overlap in most of their 10 samples.

### Polyp and tumor size relative to the gallbladder (added 2026-12-02)

Asked by the user: a reviewer's comment says polyp and tumor look alike on ultrasound, size tells them
apart, and enlarged images make size hard to judge. Same tables as the overlap check (approved
2026-12-02). Each lesion's outline area (union per class per sample, 400 by 400 grid) is given as a
share of the crop and as a share of the gallbladder outline on the same sample (a share of the
gallbladder does not change with zoom). The gallbladder's share of the crop serves as a rough zoom
measure (it also depends on the crop box and the gallbladder's own size).

| Group (strict_v1) | n | Lesion / crop, median (IQR) | Lesion / gallbladder, median (IQR) | Gallbladder / crop, median (IQR) |
|---|---|---|---|---|
| polyp only | 197 | 0.004 (0.003 to 0.006) | 0.13 (0.07 to 0.22) | 0.031 (0.020 to 0.052) |
| polyp outline, polyp and tumor | 50 | 0.018 (0.008 to 0.029) | 0.24 (0.15 to 0.38) | 0.068 (0.042 to 0.122) |
| tumor outline, polyp and tumor | 50 | 0.029 (0.018 to 0.047) | 0.45 (0.28 to 0.65) | 0.068 (0.042 to 0.122) |
| tumor only | 82 (67 with a gallbladder outline) | 0.022 (0.009 to 0.054) | 0.61 (0.42 to 0.93) | 0.051 (0.023 to 0.123) |

Table 8. Lesion size by group. Tumor-only against polyp-only, lesion / gallbladder: Mann-Whitney
p = 4e-27; gallbladder / crop: p = 0.001. Polyps per labeling project, lesion / gallbladder median:
project 15 0.22 (n = 69), 26 0.13 (n = 145), 38 0.07 (n = 33). Tumors: 116 of 133 from project 28
(lesion / gallbladder median 0.54); the 16 others have no gallbladder outline and are small in the crop
(median 0.003).

Reading: sizes are ordered polyp only < lesions named both < tumor only, so the doubly named lesions
are the middle sizes, as the comment predicts. Their images are also more enlarged (the gallbladder
fills twice the crop share of polyp-only images), which fits the comment's point on enlarged images.
Tumor-only lesions fill a median 61% of the gallbladder: mostly masses, not misjudged small polyps. On
a doubly named lesion the tumor outline is about twice the polyp outline: the two labelings drew the
lesion's extent differently. Size alone cannot say which name is right; no pathology is recorded.

## Reading

- **Any spot class and cholecystitis have enough positives for the DEC-144 rule 5 bar** (sensitivity
  at least 0.80, specificity at least 0.90), but only with a split that is chosen, not drawn at random:
  a random test part holds fewer than 10 spot positives in 6% of draws, and cholecystitis negatives are
  in so few groups that a random test part can hold almost none (5th percentile 4). The split must set
  minimum positives and negatives per class in test.
- **Tumor**: 133 positives, 87% from one labeling project and 59% in one datasource group. A test part
  with a stable per-class result for tumor costs most of its training data. This confirms the risk
  named in DIS-079; DEC-144 Consequences already allow reporting tumor without its own result.
- **Cholecystitis is entangled with the spot labels**: 47% of spot positives and 77% of tumor positives
  are also cholecystitis positive. The diffuse-only and joint models see the same images as the
  spot-only model; a cholecystitis specificity measured on stone-positive samples is possible (250
  negatives).
- **Polyp and tumor overlap** (50 samples positive for both). Which spot class takes a shared pixel is a
  model task definition question.
- **Side labels** (adenoma, cancer, wall signs) carry no information on these positives; the size
  states are rare.
- **Negatives with the gallbladder visible** are 1,000 to 2,000 per label: the useful negatives are
  far fewer than the raw counts (stone: 1,700 of 13,980).

## Limitations

- "Gallbladder visible" relies on the organ label; a sample whose project did not ask for the organ
  counts as not visible.
- The labeling-project share uses the basis tasks, which may list a task of a project that only
  confirmed the label.
- The split simulation ignores validation and any other constraint; it shows spread, not a plan.
- Labels record no surgery, pathology or clinical confirmation.
