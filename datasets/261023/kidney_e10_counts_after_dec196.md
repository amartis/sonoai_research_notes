# Epic 10 kidney counts of 261023 after DEC-192 and DEC-196

[TASK-485](../../../backlog/tasks/task-485%20-%20Epic-10-kidney-count-after-DEC-192-and-DEC-196-findings-closed-negatives-and-crops-with-an-unknown-finding-per-datasource-group-findings-alone-whole-group-folds-again-dataset-record.md)
(epic 10 kidney count after the two decisions), [DEC-192](../../decisions/DEC-192-epic10-absent-and-contested-answers-relabeling-list.md)
(epic 10, kidney disease ultrasound diagnosis: only clicked absent answers count as no, contested and
left-blank kidney crops are left out whole, the relabeling list; accepted 2026-12-10) and
[DEC-196](../../decisions/DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md) (a skipped
kidney finding task leaves out that finding only; accepted 2026-12-10). It repeats the count of
[kidney_e10_counts](kidney_e10_counts.md) (the record of [TASK-416](../../../backlog/tasks/task-416%20-%20Epic-10-kidney-count-on-261023-index-v2-five-findings-and-finding-free-kidneys-per-policy-and-datasource-group-pairs-of-findings-whole-group-folds-dataset-record-DEC-170.md), kidney count on sample-label index v2,
written before both decisions) under the decided rules. Exploratory. Aggregates only: no images, file
names, paths, datasource ids or other identifiers; datasource groups are anonymous ranks (rank 1 is the
largest group of the kidney crops that carry a finding or are finding-free under `loose_v1`, as in the old
record, 48 groups). Counts are shown as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md), counts of 1 to 4 need no masking).

Computed on 2026-12-10 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md),
plain style for local research), in memory, by `notebooks/data/e10-kidney-counts-after-dec196.ipynb` in the
code repo (branch `claude/dev01/data-t485-kidney-counts`; the notebook was run end to end and gives the same
counts as the script run). Read (standing read ok of the assist session, [DEC-167](../../decisions/DEC-167-assist-session-type-research-assistant.md)): the project dataset's
taskcrops table, sample-label index v2, the presence tables of `strict_v1` and `loose_v1` on index v2
([sample_label_presence](sample_label_presence.md); policies of
[DEC-060](../../decisions/DEC-060-first-presence-policies-of-261023.md), the first presence policies) and the
epic 10 relabeling list v1. No table was written.

Reporting checklists (CLAIM, STARD): not applicable; a count of labels, no model, no split. No confidence
intervals: every count is complete for the dataset version. The fold shares (Tables 6 and 7) come from 2,000
random assignments; a share has a binomial standard error of at most 1.1 percentage points.

## Method

- **Crop, kidney crop, datasource group.** As in the old record: a crop is an image hash plus a crop box
  ([DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md), cirrhosis sample set,
  rules 1 and 2). A **kidney crop** is a crop where some labeling task gives the kidney or one of the five
  findings (stone = `renal_calculus`, `nephritis`, hydronephrosis, cyst = `nephrocystosis`, carcinoma =
  `renal_carcinoma`; [DEC-195](../../decisions/DEC-195-epic10-reported-meaning-of-kidney-labels-use-of-nephritis.md) (epic 10, reported meaning of the kidney labels) reads `nephritis` as diffuse
  parenchymal change and `renal_carcinoma` as renal mass). The 557 crops that `strict_v1` sets aside for
  image quality are out first, as on the relabeling list.
- **Kept kidney crops.** A kidney crop that is not contested for any finding and has no finding left blank
  without a clicked answer (rules 2 and 4 of DEC-192: a crop contested for any finding is left out whole, and so is a kidney crop with a finding left blank and no clicked answer; unchanged by DEC-196). A crop with a skipped finding
  task stays, with that finding unknown (DEC-196).
- **States per finding.** Positive and closed negative are the `strict_v1` states. Unknown by reason: the
  finding's task was skipped; the crop has no answer row for the finding; open negative (a visited task left
  the finding blank; none can be left on a kept crop, since such a crop with no click is left out).
- **Finding-free kidney.** A kidney outline (a positive `kidney` row with an outline, `strict_v1`) and all five
  findings closed negative. **"Any finding"** (DEC-196 point 3): positive if any finding is positive;
  negative if all five are closed negative; unknown if none is positive and at least one is unknown.
- **Findings alone.** The finding is positive and the other four are closed negative.
- **Fold simulation**: as in the old record (datasource groups with at least one finding positive; 3, 4 and 5
  folds; 2,000 assignments of whole groups, numpy `default_rng` seed 0, a fresh generator per fold count and
  variant, groups dealt round-robin; "smallest fold" = the fold with the fewest positives of the finding).
  The old numbers are recomputed in the notebook with the old definitions and equal the old record.
  The yardstick of 10 positives in the smallest fold is the old record's; it is not a metric chosen for epic 10.

## Results

### Both decision tables reproduce

| Finding | Contested | Left blank | Skipped | All pairs | Positives lost: contested crops | Positives lost: blank crops | Positives lost: skipped crops (kept under DEC-196) |
|---|---|---|---|---|---|---|---|
| stone | 62 | 82 | 1 | 145 | 26 | 1 | 15 (of 1,903) |
| `nephritis` | 319 | 78 | 798 | 1,195 | 13 | 5 | 6 (of 1,507) |
| hydronephrosis | 21 | 83 | 10 | 114 | 10 | 0 | 2 (of 1,268) |
| cyst | 9 | 83 | 1 | 93 | 2 | 0 | 53 (of 354) |
| carcinoma | 9 | 83 | 4 | 96 | 1 | 0 | 0 (of 144) |
| All pairs | 420 | 409 | 814 | 1,643 | | | |
| Distinct crops | 376 | 83 | 806 | 1,265 | | | |

Table 1a. Table 1 of DEC-192 (relabeling list) and its lost positives, recounted (sample-label index v2;
`strict_v1`). The lost-positive columns are the `strict_v1` positives on crops left out whole for that reason, counted in turn. Under DEC-196 (a skipped task leaves out that finding only) the skipped crops are kept, so only the contested and blank columns are lost: 27 stone positives, not 42. Every cell equals the decision text (the decision shows the skipped cells of stone, cyst and
carcinoma as "<5"). The recomputed pairs equal the stored relabeling list row for row, and the recomputed
`strict_v1` pairs (53,223) equal the stored table's. Finding-free kidneys: 6,214 under `loose_v1` and 6,202
under `strict_v1`, as DEC-192 states.

| Finding | Positive on the 806 skipped crops | Closed negative on them |
|---|---|---|
| stone | 15 | 790 |
| `nephritis` | 6 | 2 |
| hydronephrosis | 2 | 793 |
| cyst | 53 | 751 |
| carcinoma | 0 | 802 |

Table 1b. Table 1 of DEC-196 (what "skip only the skipped finding" keeps on the crops with a skipped
finding task), recounted. Every cell equals the decision text. None of the 806 crops is also contested or
blank, so rule 2 of DEC-192 (a contested crop is left out whole) takes none of them out.

No difference needed an explanation.

### State of each finding on the kept kidney crops

Of 10,980 kidney crops, 376 are contested for some finding and 83 have a finding left blank (no crop is
both), so 459 are left out whole and **10,521 are kept** (Table 2).

| Finding | Positive | Closed negative | Unknown: task skipped | Unknown: no answer row | Open negative | Sum | Unknown, all reasons, % of kept crops |
|---|---|---|---|---|---|---|---|
| stone | 1,876 | 8,638 | 1 | 6 | 0 | 10,521 | 7 (0.1%) |
| `nephritis` | 1,489 | 8,229 | 798 | 5 | 0 | 10,521 | 803 (7.6%) |
| hydronephrosis | 1,258 | 9,245 | 10 | 8 | 0 | 10,521 | 18 (0.2%) |
| cyst | 352 | 10,162 | 1 | 6 | 0 | 10,521 | 7 (0.1%) |
| carcinoma | 143 | 10,365 | 4 | 9 | 0 | 10,521 | 13 (0.1%) |

Table 2. State of each kidney finding on the 10,521 kept kidney crops of 261023 (rules of DEC-192 and
DEC-196, `strict_v1` states). Each row adds up to the kept crops: the check holds for all five findings. The
positives are 27, 18, 10, 2 and 1 fewer than the 1,903, 1,507, 1,268, 354 and 144 `strict_v1` positives of
all index crops (contested and blank crops). 838 kept crops have at least one unknown finding (828 one, 10
two).

### Finding-free kidneys and "any finding"

| Label | Positive | Negative | Unknown | Left out | Sum |
|---|---|---|---|---|---|
| Any finding, all kept crops | 3,553 | 6,208 | 760 | 0 | 10,521 |
| Any finding, crops whose only finding is `nephritis` left out ([DEC-170](../../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md) rule 8) | 2,916 | 6,208 | 760 | 637 | 10,521 |

Table 3. The label "any finding" on the 10,521 kept kidney crops. In the second row the left-out column is 637 = 631 + 6: the 631 are the `nephritis`-only crops of rule 8, and leaving out the 6 ambiguous crops (below) is a placeholder for open question 1, not a choice. Negative means all five findings closed
negative; of the 6,208 crops, 6,202 have a kidney outline (the finding-free kidneys, as DEC-192 states) and 6
have none. Rule 8 of DEC-170 (the epic 10 mission, output and provisional bar) leaves out the crops whose
only finding is `nephritis`: 631 crops with a `nephritis` positive and the other four findings closed
negative. **Counted apart, ambiguous: 6 crops** with a `nephritis` positive, no other positive and some
other finding unknown. They are positive for "any finding" under the assumption of DEC-196 point 3 (the
first row); whether the bar leaves them out as "only `nephritis`" or counts them as unknown is not
decided here (open question 1). The 760 unknown crops: 729 have only `nephritis` unknown (task skipped), 31
have a stone, hydronephrosis, cyst or carcinoma unknown (alone or with `nephritis`). 78 positive crops
also have an unknown finding.

For comparison, the label made from the four findings other than `nephritis`: 2,916 positive, 7,568
closed negative (631 of them with a `nephritis` positive, 729 with the `nephritis` task skipped) and 37
unknown. Five datasource groups have only `nephritis` positives: 35 groups have a positive among the four
other findings, 40 among all five.

### Findings alone

| Finding | Positives | Alone (other four closed negative) | No other positive, an other finding unknown | With another positive |
|---|---|---|---|---|
| stone | 1,876 | 1,186 | 13 | 677 |
| `nephritis` | 1,489 | 631 | 6 | 852 |
| hydronephrosis | 1,258 | 384 | 1 | 873 |
| cyst | 352 | 120 | 52 | 180 |
| carcinoma | 143 | 53 | 0 | 90 |

Table 4. Positives on the kept kidney crops by what the other four findings are. The unknown column
holds positives with no other positive and some other finding unknown (for cyst, 52 crops, almost all
with the `nephritis` task skipped); they are not "alone" and not "with another".

For `nephritis` (rule 4 of DEC-195, epic 10 reported meaning of the kidney labels: `nephritis` is also reported on crops with no hydronephrosis and no renal mass): 739 of the 1,489 positives lie on crops with no hydronephrosis and no
renal mass (carcinoma) positive; on 732 of them both are closed negative and on 7 one of the two is
unknown. Among the 6,839 kept crops with a known `nephritis` state and the other four findings closed
negative, 631 are `nephritis` positive; the old record of [DIS-108](../../discussions/DIS-108-epic10-labeler-answers-five-kidney-finding-labels.md) (the labeler discussion) quotes 635
under `loose_v1`. **Four datasource groups have every kept kidney crop `nephritis` positive** (174, 168,
21 and 5 crops); together they hold 368 of the 1,489 positives (24.7%). Outside them, 594 positives have
no hydronephrosis and no carcinoma positive (593 with both closed negative).

### Per datasource group, against the old record

| Finding label | n new / old | Groups new / old | Largest group's share new / old | Largest three new / old | Groups with at least 10 new / old | At least 25 new / old |
|---|---|---|---|---|---|---|
| stone | 1,876 / 1,903 | 23 / 23 | 0.507 / 0.500 | 0.884 / 0.871 | 10 / 10 | 6 / 7 |
| `nephritis` | 1,489 / 1,507 | 33 / 33 | 0.209 / 0.206 | 0.469 / 0.463 | 19 / 19 | 11 / 13 |
| hydronephrosis | 1,258 / 1,268 | 24 / 25 | 0.397 / 0.394 | 0.756 / 0.750 | 10 / 10 | 6 / 6 |
| cyst | 352 / 354 | 24 / 24 | 0.386 / 0.384 | 0.702 / 0.698 | 5 / 5 | 4 / 4 |
| carcinoma | 143 / 144 | 16 / 16 | 0.308 / 0.306 | 0.720 / 0.715 | 3 / 3 | 3 / 3 |
| Any finding | 3,553 / 3,606 | 40 / 40 | 0.375 / 0.370 | 0.673 / 0.663 | 22 / 22 | 16 / 16 |
| Finding-free kidney | 6,202 / 6,214 | 42 / 42 | 0.193 / 0.192 | 0.419 / 0.418 | 35 / 35 | 28 / 28 |

Table 5. Positives per datasource group: new (after DEC-192 and DEC-196, `strict_v1`, kept crops) against
old (`loose_v1`, the record of TASK-416, recomputed in the notebook; it equals that record). Shares are of
the label's positives (for the finding-free kidney, of its crops); "largest three" is the three groups with most positives of the finding. The old finding-free
numbers use all five findings negative (closed or open); the new ones need closed negatives. The
largest stone group is rank 1 in both, with 952 of the 1,876 stone positives (0.507), 500 hydronephrosis, 136
cyst, 28 carcinoma and 138 `nephritis` positives, unchanged by either decision.

### Folds over whole datasource groups

| Finding | 3 folds: median smallest fold, old / new | Share of assignments under 10, % old / new | 4 folds: median | Share under 10 | 5 folds: median | Share under 10 |
|---|---|---|---|---|---|---|
| stone | 94 / 86 | 0.0 / 0.2 | 48 / 40 | 2.2 / 3.2 | 27 / 23 | 10.8 / 13.4 |
| `nephritis` | 306 / 299 | 0.0 / 0.0 | 159 / 152 | 0.0 / 0.0 | 92 / 88 | 0.0 / 0.0 |
| hydronephrosis | 141 / 137 | 0.5 / 1.4 | 35 / 32 | 5.8 / 10.2 | 17 / 16 | 21.9 / 33.9 |
| cyst | 43 / 42 | 0.4 / 0.4 | 21 / 20 | 8.4 / 9.0 | 13 / 12 | 29.6 / 32.3 |
| carcinoma | 17 / 17 | 19.2 / 20.4 | 7 / 7 | 62.0 / 62.6 | 4 / 3 | 90.8 / 91.9 |
| All five at least 10 in every fold, % of assignments | | 80.4 / 79.0 | | 35.5 / 34.3 | | 6.7 / 6.3 |

Table 6. For each finding and fold count: the median number of positives in the smallest fold, and the share of the 2,000 random assignments in which the smallest fold has fewer than 10 positives, over the 2,000 random assignments of the 40 datasource
groups with a finding to 3, 4 and 5 folds (seed 0): old (`loose_v1`) against new (kept crops, DEC-192 and
DEC-196). The best assignment found at 3 folds has a smallest fold of 138 stone, 443 `nephritis`, 248
hydronephrosis, 55 cyst and 47 carcinoma crops (old: 165, 365, 246, 57, 47); at 4 folds 68, 238, 159, 31, 31;
at 5 folds 33, 76, 30, 16, 16. These ceilings are not fair expectations. The new run orders the groups by
their own sizes, so its assignments are not the old ones; the paired check (new counts, old group order, same
seed) gives the same picture: shares under 10 at 3, 4 and 5 folds of 0.2, 2.7, 13.8 for stone, 1.0, 10.3, 34.6
for hydronephrosis, 0.4, 10.0, 32.8 for cyst and 20.0, 63.7, 91.4 for carcinoma.

| Finding | 3 folds: median, old / new | Share under 10, % | 4 folds: median | Share under 10 | 5 folds: median | Share under 10 |
|---|---|---|---|---|---|---|
| stone | 74 / 65 | 0.2 / 0.4 | 40 / 34 | 3.1 / 4.6 | 21 / 19 | 15.8 / 19.6 |
| `nephritis` | 265 / 259 | 0.0 / 0.0 | 134 / 128 | 0.0 / 0.0 | 78 / 75 | 0.1 / 0.1 |
| hydronephrosis | 75 / 72 | 0.8 / 2.1 | 28 / 25 | 7.7 / 15.4 | 15 / 13 | 28.6 / 44.2 |
| cyst | 33 / 31 | 0.4 / 0.8 | 17 / 17 | 12.0 / 13.0 | 11 / 10 | 40.8 / 45.0 |
| carcinoma | 13 / 12 | 31.8 / 35.0 | 6 / 5 | 76.3 / 78.4 | 3 / 3 | 97.8 / 98.6 |
| All five at least 10, % | | 67.6 / 64.1 | | 20.6 / 18.6 | | 1.5 / 0.8 |

Table 7. As Table 6 (median number of positives in the smallest fold, and share of the 2,000 assignments in which it has fewer than 10) with the largest stone datasource group left out (39 groups; new totals 924 stone,
1,351 `nephritis`, 758 hydronephrosis, 216 cyst and 115 carcinoma positives).

### What changed against the record of TASK-416

| Count compared | Old record (`loose_v1`) | After DEC-192 and DEC-196 |
|---|---|---|
| Positives: stone, `nephritis`, hydronephrosis, cyst, carcinoma | 1,903, 1,507, 1,268, 354, 144 | 1,876, 1,489, 1,258, 352, 143 |
| Crops with at least one finding; groups | 3,606; 40 | 3,553; 40 |
| Finding-free kidneys; groups | 6,214; 42 | 6,202; 42 |
| Negatives | closed and open (about 3,120 open per finding) | closed only; no open negative on a kept crop |
| Unknown findings | not counted apart | 838 kept crops with at least one; `nephritis` 803 |
| Groups with hydronephrosis | 25 | 24 |

Table 8. Differences from the old record. Rule 3 of DEC-192 (a skipped crop left out whole) would have
cost 53 of the 354 cyst positives; DEC-196 keeps them, so the cyst count falls by 2 only (contested crops).

## Reading

- **Which findings can hold a bar under whole-group folds.** With 10 positives in the smallest fold as the
  yardstick (the old record's; not a metric of epic 10), the counts allow: `nephritis` at 3, 4 and 5 folds (under 10
  in 0.0% of assignments, 33 groups, largest 20.9%); stone, hydronephrosis and cyst at 3 folds (under 10 in
  0.2%, 1.4% and 0.4% of assignments) and, with more risk, at 4 folds (3.2%, 10.2%, 9.0%); at 5 folds none of
  the three holds reliably (13.4%, 33.9%, 32.3%). Carcinoma holds only at 3 folds and then in 79.6% of the
  assignments (median 17); at 4 and 5 folds it fails in 62.6% and 91.9%. All five findings at least 10 in every
  fold: 79.0% of the assignments at 3 folds, 34.3% at 4, 6.3% at 5. Assumption on the design: a per-group score needs groups with both
  positives and negatives. Groups with at least 10 positives are 10 (stone), 19, 10, 5 and 3 (carcinoma);
  with at least 25: 6, 11, 6, 4 and 3.
- **What changed.** Little, in size: the positives fall by 1.4% (stone) to 0.6% (cyst), the group counts
  stay (hydronephrosis 25 to 24), the groups with at least 25 stone and `nephritis` positives fall from 7 to 6
  and from 13 to 11. The simulated shares worsen by 0 to 3 percentage points for stone, cyst and carcinoma,
  and for hydronephrosis by 0.9 (3 folds), 4.4 (4 folds) and 12.0 (5 folds); the paired check shows that this
  is the change in counts, not the order of the groups. DEC-196 (a skipped finding task leaves out that finding only) is what keeps the cyst count: without it,
  cyst would have 299 positives instead of 352.
- **Stone is still one datasource group.** Rank 1 holds half of the stone positives (952 of 1,876; 0.507), and
  leaving it out cuts the stone fold counts (median 65, 34 and 19 at 3, 4 and 5 folds) and carcinoma is then under 10 in the smallest fold in 35.0% of the assignments at 3 folds.
- **`nephritis` is the finding with the unknowns.** 803 kept crops (7.6%) have an unknown `nephritis`, and
  729 crops are unknown for "any finding" only because of it; the other four findings have 7 to 18 unknown
  crops each. The four datasource groups with every kept crop positive for `nephritis` hold a quarter of its
  positives, and five groups have no positive other than `nephritis`.
- **Alone.** Stone alone is 1,186 of 1,876 positives (63.2%), cyst 120 of 352 (34.1%), carcinoma 53 of 143
  (37.1%), hydronephrosis 384 of 1,258 (30.5%) and `nephritis` 631 of 1,489 (42.4%): a score of
  hydronephrosis or cyst on crops with no other finding has 384 and 120 positives to rest on.

## Open questions (choices for [TASK-424](../../../backlog/tasks/task-424%20-%20Decide-epic-10-dataset-preparation-and-splitting-public-sets-admitted-for-training-folds-over-whole-datasource-groups-the-largest-stone-group-open-and-closed-negatives-where-a-mixed-pool-is-stored-DEC-170.md) and [TASK-425](../../../backlog/tasks/task-425%20-%20Decide-epic-10-metrics-score-and-final-bar-per-finding-any-finding-with-and-without-nephritis-intervals-over-datasource-groups-outline-score-DEC-170.md), not decided here)

1. **"Any finding" with `nephritis` unknown or alone** (for TASK-425, decide epic 10 metrics): the 6 crops
   with a `nephritis` positive and another finding unknown (positive, unknown, or left out); the 729 crops
   unknown only because the `nephritis` task was skipped (unknown under DEC-196 point 3, or negative if "any
   finding" for the bar is built from the four other findings, which gives 7,568 negatives and 37 unknown).
2. **Finding-free kidneys without an outline** (for TASK-424, decide dataset preparation and splitting): 6 kept
   crops have all five findings closed negative and no kidney outline; counted as negative for "any finding",
   not as finding-free kidneys.
3. **The number of folds and the place of carcinoma and the largest stone group** (TASK-424, TASK-425): the
   counts above are the base; the old record ([kidney_e10_counts](kidney_e10_counts.md), Reading) calls the carcinoma count (144 crops in 16 groups, largest three 72%) "the limit for the design"; the new count is 143 crops in 16 groups, largest three 72.0%.
4. **Training with an unknown finding** (TASK-424): a crop known for four findings and unknown for one
   (838 crops, 803 for `nephritis`) needs a masked loss or a per-finding subset; the presence tables hold the
   state, the training code does not exist yet.

## Limits

- "Unknown, no answer row" (5 to 9 crops per finding) are crops where the finding's labeling project did not
  visit the crop; they are unknown, not negative.
- A kidney crop is defined by the tasks that give the kidney or a finding; 3,042 crops with a finding row but no task that
  gives the kidney or a finding are not kidney crops here.
- The fold simulation reads how the datasource groups spread the findings; it is not a split proposal, and
  old and new simulation draws differ by chance within about 1 to 2 percentage points (2,000 draws).
- Crops are not independent samples of patients: there is no patient key.
