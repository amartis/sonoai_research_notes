# 2026-12-01

The difficulty met when setting up hepatitis training for epic 5: the two labeling passes of
dataset 261023 almost never agree on hepatitis. Written by Claude (Opus 5.5) in a consult
session at the user's request. A dated note of a difficulty and how the epic handles it so far,
not an EXP record and not a decision. Exploratory. Aggregates only: no images were opened, no
table was read for this note, and no file names or identifiers are given.

Abbreviations and terms: **epic 5**, the research epic on liver hepatitis
([DEC-139](../../decisions/DEC-139-epic5-mission-liver-hepatitis.md), epic 5 mission; [epic page](../../epics/epic5-liver-hepatitis.md)).
**Choice pass**: a labeling project where the reader ticks a disease for the whole image, with no
outline (for hepatitis, projects 35 and 49). **Polygon pass**: a labeling project where the reader
outlines the area that shows the disease (for hepatitis, projects 7, 14, 36 and 52). **Region**: one
image and its region number, across projects; two passes on one region are the only place where two
human judgements can be compared ([labeling QA measures](../../datasets/261023/labeling_qa_measures.md), Terms).
**Positive agreement**: 2 x both / (2 x both + only one + only the other). κ, Cohen's kappa (1 =
perfect agreement, 0 = chance level). **strict_v1**: the strictest presence policy, the reading of
the labels that epics 1, 3 and 5 train on ([DEC-060](../../decisions/DEC-060-first-presence-policies-of-261023.md)).

## Summary

1. **Hepatitis has the lowest agreement between passes of all labels in 261023: κ = 0.055.** On
   the 2,244 liver regions that both the choice pass (project 35) and the polygon pass (project 36)
   labelled, both gave hepatitis on 37, only the choice pass on 335, only the polygon pass on 108
   (Table 1). Positive agreement is 0.143 (computed here from those counts). For comparison:
   cirrhosis κ = 0.467, hemangioma 0.717, hepatic cyst 0.737 (Table 2).
2. **The passes use the word differently, not only carelessly.** The choice pass gave hepatitis on
   16.6% of these regions (372 of 2,244), the polygon pass on 6.5% (145 of 2,244), 2.6 times less.
   Where the choice pass said hepatitis, the polygon pass drew a hepatitis outline on only 37 of
   376 regions (9.8%, 95% CI 7.2-13.3), but drew some diffuse liver disease (hepatitis,
   cirrhosis, precirrhosis or steatosis) on 368 of 376 (97.9%)
   ([choice against polygon check](../../datasets/261023/choice_polygon_check.md)). So both readers
   saw a diseased liver; they named it differently. The QA record reads this as different working
   definitions between passes ([labeling QA measures](../../datasets/261023/labeling_qa_measures.md),
   "What this means", point 4).
3. **No reference standard settles it.** Each task has one annotation; no labeler identity, review
   status or record of how a disagreement was settled exists in the sheets, and no biopsy, blood
   test or clinical record comes with the images. It is unknown whether the two passes were made by
   different people.
4. **What epic 5 decided.** The user (2026-12-01) chose hepatitis alone for epic 5, read the label as
   the reader's judgement of hepatitis signs on the image, and **left out every sample whose
   hepatitis choice and hepatitis polygon disagree**; polygons of other diffuse diseases are not
   compared ([DEC-139](../../decisions/DEC-139-epic5-mission-liver-hepatitis.md) rules 2 to 4).
5. **What this costs training.** Few positives remain: under strict_v1 (index v1) hepatitis has 336
   positives and 441 contested positives, which strict_v1 already treats as unknown
   ([sample-label presence](../../datasets/261023/sample_label_presence.md), Table 4). Since the choice
   pass labelled about twice as many crops as the polygon pass (1,117 against 501;
   [labels-261023](../../../docs/labels-261023.md)), many of the remaining positives will likely have
   **no outline**. The epic 3 training form gives such a positive no training signal: its pixels
   all carry the full allowed-class set, and the project's pixel loss counts such pixels nowhere
   ([DEC-110](../../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md) rule 4,
   epic 3 task form). Checked on made-up tensors with `marginalized_ce_term`: loss 0, gradient 0.
   The exact counts are the job of [TASK-331](../../../backlog/tasks/task-331%20-%20Epic-5-hepatitis-count-on-261023-positives-negatives-and-left-out-samples-the-two-labeling-passes-disagree-per-datasource-group-labeling-project-and-policy-co-labels-with-other-diffuse-diseases-dataset-record-DEC-139.md) (epic 5 hepatitis count).
6. **A risk that leaving out the disagreeing samples does not remove (the analyst's reading).** The
   κ above comes from one pair of passes, projects 35 and 36, part of the staged projects 33 to 47
   that rest on 4 datasources; projects 49 and 52 form a second pair, not in Table 1. The hepatitis
   polygons of projects 7 and 14 were judged once, with no second pass
   ([labeling QA measures](../../datasets/261023/labeling_qa_measures.md), "What this means", point
   2), so their reliability is not measured at all. If
   the single-pass labels disagree with a second reader as often as the overlap does, the kept
   positives still hold many labels another reader would not give. The rule removes known
   disagreements, not unknown ones.

## Observations

Table 1. Hepatitis choices of project 35 against hepatitis polygons of project 36 on the same liver
region, dataset 261023, n = 2,244 regions of project 36 without a skip. Counts from
[labeling QA measures](../../datasets/261023/labeling_qa_measures.md) Table 6 and its notes; the
shares and the positive agreement are computed here from those counts. No interval in the source;
regions are not independent (4 datasources).

| Measure | Value |
|---|---:|
| Both passes: hepatitis | 37 |
| Choice pass only | 335 |
| Polygon pass only | 108 |
| Neither (2,244 minus the three rows above) | 1,764 |
| Share with hepatitis, choice pass | 16.6% (372 of 2,244) |
| Share with hepatitis, polygon pass | 6.5% (145 of 2,244) |
| Positive agreement | 0.143 |
| Cohen's kappa | 0.055 |

Table 2. Cohen's kappa between choice pass and polygon pass for selected disease labels of 261023,
same source, lowest and highest of the list there. Liver labels in bold.

| Label | κ |
|---|---:|
| **`hepatitis`** | **0.055** |
| **`hepatic_steatosis__2`** | **0.154** |
| **`hepatic_steatosis__3`** | **0.173** |
| `nephritis` | 0.231 |
| **`hepatic_cirrhosis`** | **0.467** |
| **`hemangioma`** | **0.717** |
| **`hepatic_cyst`** | **0.737** |
| `cystolithiasis` | 0.833 |

Reading: the diffuse liver labels (hepatitis, steatosis grades, cirrhosis) agree far less than the
spot liver labels (hemangioma, cyst). This fits the general expectation that a diffuse change is
harder to name on B-mode than a spot lesion; that expectation is the analyst's, not checked against
literature here.

## Done

- Read the committed records cited above; no table was read and no run was used.
- Wrote a quick explanation notebook for the user (local, not committed:
  `notebooks/quick/epic5-hepatitis-target-form.ipynb`) on which epic 5 samples train under which
  target form.

## Next

- [TASK-331](../../../backlog/tasks/task-331%20-%20Epic-5-hepatitis-count-on-261023-positives-negatives-and-left-out-samples-the-two-labeling-passes-disagree-per-datasource-group-labeling-project-and-policy-co-labels-with-other-diffuse-diseases-dataset-record-DEC-139.md) (epic 5 hepatitis count): exact positives with and without a polygon, left-out samples, groups.
- [TASK-333](../../../backlog/tasks/task-333%20-%20Decide-epic-5-model-task-definition-target-form-image-level-head-pixel-target-read-as-an-image-score-as-in-epic-3-or-both-a-side-class-beside-hepatitis-targets-of-positives-without-a-polygon-DEC-139.md) (epic 5 model task definition): the target form, so that positives without a polygon can train.
- Not started, possible: a literature note in `research_notes/literature/` on reader agreement for
  hepatitis and other diffuse liver disease on B-mode ultrasound, and on training with labels two
  readers disagree on. Every reference would be checked by DOI before it is cited.
- Open question for the labeling lead (not asked yet): what working definition of hepatitis each
  pass used.
