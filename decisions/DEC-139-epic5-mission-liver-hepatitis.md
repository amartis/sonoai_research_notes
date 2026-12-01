---
id: DEC-139
title: Mission of the fifth research epic - an image-level hepatitis score on 261023, as read by readers from the image; samples whose two labeling passes disagree on hepatitis are left out
status: accepted
area: [training, datasets]
created: 2026-12-01
from: [DIS-077]
related: [DEC-065, DEC-100, DEC-101, DEC-103, DEC-123, DEC-140]
superseded_by:
---
# DEC-139: Mission of epic 5 - liver hepatitis

## Context

The user asked for an epic on diffuse liver diseases and chose hepatitis alone (2026-12-01). Counts
and the answers are in [DIS-077](../discussions/DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md)
(epic 5 mission discussion). The hepatitis label has 336 positives under strict_v1 (presence policy,
index v1), 441 contested positives, and the lowest agreement between the choice pass and the polygon
pass of all labels (Cohen's kappa 0.055). Labels record no biopsy, blood test or clinical
confirmation.

## Decision

1. **Mission.** A 2D B-mode model on dataset version 261023 that gives one image-level hepatitis
   score per image, for use as a reader's aid with an adjustable threshold. Claim: agrees with
   readers on datasource groups not seen in training. Not "diagnoses hepatitis".
2. **Class.** `hepatitis` is the only class with a bar. Whether another liver disease is trained or
   reported beside it (a side class, as ascites in epic 3,
   [DEC-100](DEC-100-epic3-mission-spot-liver-diseases.md) rule 2) is decided in the model task
   definition topic (rule 7).
3. **What the label means.** A hepatitis label is the reader's judgement of hepatitis signs seen on
   the image (the user, 2026-12-01).
4. **Disagreeing samples are left out.** A sample whose hepatitis per-image choice (choice pass,
   projects 35 and 49) and hepatitis polygon (polygon pass, projects 7, 14, 36 and 52) disagree is
   left out of epic 5: not in training, validation or test. Disagree means one pass gives hepatitis
   and the other pass, present on the same sample, does not. Only the hepatitis choice and the
   hepatitis polygon are compared: polygons of other diffuse diseases (cirrhosis, precirrhosis,
   steatosis) count neither as agreement nor as disagreement. A sample labelled by one pass only is
   kept. Assumption, checked by the first data task: these are the contested positives that strict_v1
   already sets aside (441 on index v1), or nearly.
5. **Labels.** Sample-label index v2 ([DEC-101](DEC-101-group-skip-and-sample-label-index-v2.md),
   labeling-group skip), read by the existing presence policies. An unknown pair is never a negative.
   Which policies train, and which negatives count, are decided in the dataset preparation and
   splitting topic, with [DEC-100](DEC-100-epic3-mission-spot-liver-diseases.md) rule 3 and
   [DEC-103](DEC-103-epic3-negatives-and-contested-labels.md) (epic 3 negatives) as the references.
6. **Output and provisional bar.** Image level. On test groups, at a threshold fixed on validation:
   sensitivity at least 0.80, specificity at least 0.90, validation minus test at most 0.10 (epic 3's
   numbers, DEC-100 rule 4; the analyst's, not from literature). AUC with a 95% interval is reported.
   The metrics topic may change the bar before the first test result, and decides whether the
   positives left after rule 4 are enough for a bar at all.
7. **Topics.** Epic 5's records and tasks are organised in five topics, each settled in its own
   consult session, with the epic 1 and epic 3 answers as references (DIS-077 Table 3): model task
   definition; dataset preparation and splitting; metrics; training model choice; optimisation. A
   first count of the hepatitis data comes before them. The epic page has one status section per
   topic ([DEC-140](DEC-140-epic-status-page-sections-per-topic.md), page sections per topic).
8. **Board.** Label `epic5`; milestone m-1 (train on dataset 261023) fits; no new milestone. Page:
   `research_notes/epics/epic5-liver-hepatitis.md`; terms file:
   `docs/glossary/epic5-liver-hepatitis.md`.

The user accepted this decision on 2026-12-01 ("ok" to the proposal in DIS-077).

## Consequences

- Epic 5 does not depend on the verdicts of epic 1 or epic 3; it reuses their methods and code.
- No relation to [epic 4](../epics/epic4-public-ultrasound-datasets.md) (public ultrasound datasets)
  is named; until a record names one, epic 5 uses 261023 only.
- With rule 4 the positives may be too few for a bar on test groups. If the first count shows this,
  the mission comes back to the user before any split is made.
- Any topic DEC that departs from rules 2 to 6 needs its own DEC.
