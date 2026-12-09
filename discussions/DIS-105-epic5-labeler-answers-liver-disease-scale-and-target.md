---
id: DIS-105
title: Epic 5 - the labeler's answers on the liver disease scale, what the other labeling pass says on the 441 left-out samples, and whether the target stays "hepatitis"
status: concluded
created: 2026-12-09
outcomes: []
related: [DIS-077, DIS-104, DEC-139, DEC-182, DEC-183, DEC-161, DEC-181]
---
# DIS-105: Epic 5 - the labeler's answers on the liver disease scale and the target

## Question

The [liver disease continuum study](../literature/epic5-liver-disease-continuum-label-ambiguity-study.md)
(accepted by the user on 2026-12-03) ended with six questions to the labeler lbld01 (its Section 7). The
user brought the answers on 2026-12-09, the day the first hepatitis count came in
([hepatitis_e5_counts.md](../datasets/261023/hepatitis_e5_counts.md); [TASK-331](../../backlog/tasks/task-331%20-%20Epic-5-hepatitis-count-on-261023-positives-negatives-and-left-out-samples-the-two-labeling-passes-disagree-per-datasource-group-labeling-project-and-policy-co-labels-with-other-diffuse-diseases-dataset-record-DEC-139.md), epic 5 hepatitis count).
The epic 5 status page (Next, point 4) set this session's questions: what the answers mean for epic 5
(liver hepatitis; mission [DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md)), and whether rule 4 of DEC-139 (samples whose choice pass and polygon
pass disagree on hepatitis are left out) changes.

## The labeler's answers

| Question of the study, Section 7 | Answer of the labeler lbld01 (as given to the user) |
|---|---|
| 1. Which signs made you choose `hepatitis` (texture, brightness, portal vein walls, gallbladder wall, liver size or edge)? | All of them; the edge when it is captured; not liver size, which cannot be measured from one frame |
| 2. Acute hepatitis, chronic hepatitis, or both? Can they be told apart on one image? | Hard to differentiate |
| 3. Is the order normal, hepatitis, precirrhosis, cirrhosis? Is steatosis on the same line? | Yes, that is the order; steatosis is on a different line |
| 4. When an image was between two diagnoses, what did you mark? | "I tried to mark the harder" |
| 5. Does "poisonous liver" differ from steatosis on the image? Does it need its own label? | It looks similar to steatosis on the ultrasound image |
| 6. Which relations are missing from your list and from Table 2 of the study? | Nothing particular; Table 2 is good |

Table 1. The six answers, shortened; the user passed them on in the assist session of 2026-12-09.

## What the other labeling pass says on the 441 left-out samples

Counted on 2026-12-09 by script on project dataset 261023 (sample-label index v2, presence policy
strict_v1; the tables TASK-331 was approved to read). The count reproduces 351 hepatitis positives and
441 left-out samples (333 and 108). On every left-out sample the choice pass is labeling project 35 and
the polygon pass is labeling project 36.

| What the other pass gives | Choice pass gives hepatitis, polygon pass does not (n = 333) | Polygon pass gives hepatitis, choice pass does not (n = 108) | Both (n = 441) |
|---|---|---|---|
| Cirrhosis | 187 | 3 | 190 |
| Precirrhosis | 59 | 0 | 59 |
| A harder diagnosis (cirrhosis or precirrhosis) | 246 (73.9%) | 3 (2.8%) | 249 (56.5%) |
| Steatosis grade 1 to 3 only | 46 | 32 | 78 |
| Another liver disease label (41 of the 50 with steatosis too) | 34 | 16 | 50 |
| Steatosis grade 0 only (read as "no diffuse disease"; the analyst's assumption, there is no "normal" answer) | 7 | 55 | 62 |
| Nothing | 0 | 2 | 2 |

Table 2. The 441 samples left out by DEC-139 rule 4, by what the pass that does not give hepatitis gives
instead; exclusive rows, the harder diagnosis first.

Read together with the count record (37 samples where both passes give hepatitis):

- Of the 370 samples where the choice pass gives hepatitis and the polygon pass is present, the polygon
  pass gives hepatitis on 37 (10.0%) and hepatitis or a harder diagnosis on 283 (76.5%).
- Of the 145 samples where the polygon pass gives hepatitis and the choice pass is present, the choice
  pass gives hepatitis on 37 (25.5%); where it disagrees it mostly gives steatosis or no diffuse disease
  (87 of 108), a harder diagnosis on 3.
- 311 of the 351 positives have a hepatitis polygon and no choice pass: one reading, not checked by a
  second one.
- The class "hepatitis, precirrhosis or cirrhosis" under strict_v1 has 1,906 positives (hepatitis only
  351, precirrhosis only 205, cirrhosis only 1,350; no sample is positive for two of them) in 30
  datasource groups; the six largest groups hold 70.8%. With the 249 left-out samples that carry
  hepatitis in one pass and a harder diagnosis in the other, it would have 2,155.

## Reading (the analyst's, nothing decided)

1. The answers fit the study: hepatitis, precirrhosis and cirrhosis are steps on one scale, steatosis is
   a separate judgement, and an in-between image was marked with the harder step.
2. The two passes rarely agree on the exact step "hepatitis" (10.0% and 25.5%), but in one direction they
   mostly agree that the image is at least hepatitis (76.5%). "Exactly hepatitis" is a weakly reproducible
   label on this dataset; "hepatitis or harder" is a far more reproducible one. In the other direction the
   disagreement is at the low end of the scale (hepatitis against steatosis or no diffuse disease).
3. Under the target of [DEC-182](../decisions/DEC-182-epic5-task-form-pixel-target-hepatitis-image-score.md) (epic 5 task form: hepatitis only), cirrhosis and precirrhosis images are
   plain negatives, although on the labeler's scale they are more than hepatitis, and the 190 left-out
   samples with hepatitis in one pass and cirrhosis in the other show that readers do not hold that line.
4. The signs named in answer 1 (portal vein walls, gallbladder wall, edge) lie partly outside the liver
   outline: a judgement on the whole image, which fits one score per image.

## Options considered

- **A. Keep the target "hepatitis"** (DEC-182, [DEC-183](../decisions/DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md), epic 5 dataset preparation and split): 351
  positives; cirrhosis and precirrhosis are negatives; the 441 stay out. The model must separate
  hepatitis from cirrhosis, which the two passes do not do consistently.
- **B. Target "hepatitis or harder"** (the first cut-off of the labeler's scale), one binary score:
  positives are hepatitis, precirrhosis and cirrhosis samples and the 249 left-out samples of Table 2
  with a harder diagnosis in the other pass (about 2,155); the other 192 left-out samples stay out;
  sensitivity is reported per step (hepatitis, precirrhosis, cirrhosis), so the hepatitis step stays
  visible with its 351 samples. About 71% of the positives are cirrhosis.
- **C. An ordinal target** with the steps normal, hepatitis, precirrhosis, cirrhosis, read per cut-off, as
  epic 6 (hepatic steatosis; [DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md) mission, [DEC-181](../decisions/DEC-181-epic6-grading-variability-level-shift-reference-grading.md) proposed grading variability) reads its grades; a
  sample contested between two steps gets both as its allowed classes. The closest to the labeler's
  model; the largest change of task code and mission.

B and C change the mission (DEC-139 rules 1 to 4) and supersede DEC-182 and DEC-183 in part; the fold
maker code ([TASK-444](../../backlog/tasks/task-444%20-%20Epic-5-fold-maker-five-folds-of-whole-datasource-groups-with-the-most-equal-positives-and-minimum-counts-per-fold-five-rotations-hepatitis-candidate-table-synthetic-tests-DEC-183.md), epic 5 fold maker) stays usable with another candidate table.

## Conclusion

The user decided on 2026-12-09: **the target stays "hepatitis"** (option A). The analyst had recommended
option B ("hepatitis or harder"); the user kept the mission as it is. So nothing is superseded: DEC-139
(epic 5 mission) rule 4 stands and the 441 samples stay out; DEC-182 (epic 5 task form) and DEC-183 (epic
5 dataset preparation and split) stand; the fold sample file of [TASK-445](../../backlog/tasks/task-445%20-%20Epic-5-fold-file-on-261023-five-folds-of-whole-datasource-groups-for-hepatitis-sample-file-with-its-enc1-copy-and-dataset-record-with-counts-per-fold-DEC-183.md) (epic 5 fold file) is written
for this target. No new decision record.

What this discussion leaves for the open topics of epic 5:

- Metrics ([TASK-335](../../backlog/tasks/task-335%20-%20Decide-epic-5-metrics-image-score-threshold-rule-final-bar-values-and-a-specificity-bar-on-cirrhosis-or-steatosis-negatives-intervals-over-groups-checkpoint-selection-per-sample-record-DEC-139.md), epic 5 metrics decision): with cirrhosis and precirrhosis as negatives, the
  specificity on those negatives is where the weak line between the steps will show; Table 2 is the
  evidence for reporting it separately.
- The reading of results: 311 of the 351 positives come from one pass, and where a second pass exists it
  confirms "exactly hepatitis" in 10.0% (n = 370) and 25.5% (n = 145) of cases. A sensitivity below the
  bar may reflect the label as much as the model.
- The liver disease continuum study also serves epic 6 (hepatic steatosis): its grading variability topic
  uses the same evidence, and answer 5 ("poisonous liver" looks like steatosis) belongs there.

## Open questions

- Whether both passes were labelled by the same person is not in the tables read.
- "No diffuse disease" is read from steatosis grade 0 alone; there is no "normal" answer in the choice
  pass.
- Under B or C the negatives need a rule for samples with an unknown precirrhosis state (precirrhosis is
  known on 2,238 samples only).
- "Poisonous liver" looks like steatosis to the labeler: a point for epic 6, not acted on here.
