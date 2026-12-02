---
id: DEC-144
title: Mission of epic 7 - gallbladder spot and diffuse diseases on 261023, outlined and scored per image by three models (spot, diffuse, joint)
status: accepted
area: [training, datasets]
created: 2026-12-01
from: [DIS-079]
related: [DEC-041, DEC-100, DEC-103, DEC-112, DEC-139, DEC-140, DEC-142]
superseded_by:
---
# DEC-144: Mission of epic 7 - gallbladder diseases

## Context

The user asked for an epic that diagnoses gallbladder diseases and, after reviewing the gallbladder
labels in a quick-check notebook, chose four labels and three models (2026-12-01). Counts and the
answers are in [DIS-079](../discussions/DIS-079-epic7-gallbladder-diseases-mission-output-models-topics.md)
(epic 7 mission discussion). Labels record no surgery, pathology or clinical confirmation.

## Decision

1. **Mission.** 2D B-mode models on dataset version 261023 that outline gallbladder diseases and
   score each per image, for use as a reader's aid with an adjustable threshold. Claim: agrees with
   readers on datasource groups not seen in training. Not "diagnoses gallbladder disease".
2. **Classes.** Spot: `gallbladder_polyp`, `gallbladder_stone`, `gallbladder_tumor`, three
   independent classes ([DEC-041](DEC-041-label-groups-per-recipe.md), label groups per recipe).
   Diffuse: `cholecystitis`. Any side class (the gallbladder organ, adenoma and cancer choices, size
   states, wall signs) is decided in the model task definition topic (rule 7).
3. **Three models.** (a) spot-only: the three spot classes; (b) diffuse-only: cholecystitis;
   (c) joint: one model with two prediction layers, one for the spot classes and one for
   cholecystitis. The three share one split and one set of metrics. Each model is judged on its own
   classes. The joint model is kept only if it is no worse than the single models on each class;
   "no worse" is defined in the metrics topic.
4. **Labels.** Sample-label index v2 read by the existing presence policies. An unknown pair is never
   a negative. Which policies train and which negatives count are decided in the dataset preparation
   and splitting topic, with [DEC-100](DEC-100-epic3-mission-spot-liver-diseases.md) rule 3 and
   [DEC-103](DEC-103-epic3-negatives-and-contested-labels.md) (epic 3 negatives) as references.
5. **Output and provisional bar.** Spot classes: an outline and an image score per class.
   Cholecystitis: an image score; its outline is reported (Dice) with no bar. Bar per image on test
   groups, at a threshold fixed on validation, for "any spot class" and for cholecystitis:
   sensitivity at least 0.80, specificity at least 0.90, validation minus test at most 0.10. These are
   epic 3's numbers ([DEC-100](DEC-100-epic3-mission-spot-liver-diseases.md) rule 4), the analyst's
   choice, not from literature. Per-class results and AUC with a 95% interval are reported. The
   metrics topic may change the bar before the first test result.
6. **Success.** The epic succeeds if, for "any spot class" and for cholecystitis, some model meets
   the bar.
7. **Topics.** Six topics, each settled in its own consult session after a first count of the four
   labels: model task definition; dataset preparation and splitting; metrics; training model choice;
   optimisation (board labels as in [DEC-140](DEC-140-epic-status-page-sections-per-topic.md), page
   sections per topic); and benchmark, a new topic with board label `topic-bench` (comparing our
   models with other solutions and on public datasets). The discussion points per topic are DIS-079
   Table 4.
8. **Benchmark later.** The benchmark plan is decided in its topic. Until then training uses 261023
   only, and a public set is never used for training without a new DEC. No public set with
   gallbladder disease masks was found on 2026-12-01 (DIS-079 Table 3).
9. **Board.** Label `epic7`; milestone m-1 (train on dataset 261023) fits; no new milestone. Page:
   `research_notes/epics/epic7-gallbladder-diseases.md`; terms file:
   `docs/glossary/epic7-gallbladder-diseases.md`.

## Consequences

- Epic 7 does not depend on the verdicts of epics 1, 3 or 5; it reuses their methods and code.
- [Epic 4](../epics/epic4-public-ultrasound-datasets.md) (public ultrasound datasets) downloads
  UIdataGB ([DEC-142](DEC-142-epic4-disease-label-public-sets-common-box.md)); its use in epic 7 is a
  benchmark topic question.
- If the first count shows too few tumor positives in test groups, rule 5's "any spot class" bar
  stands, and the tumor class is reported without its own result; the count comes back to the user.
- Any topic DEC that departs from rules 2 to 8 needs its own DEC.
