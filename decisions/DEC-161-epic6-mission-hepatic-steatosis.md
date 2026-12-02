---
id: DEC-161
title: Mission of epic 6 - an image-level steatosis grade score on 261023, tested on datasource groups not seen in training and on the biopsy-labelled Byra set, held out as an external test set
status: accepted
area: [training, datasets]
created: 2026-12-02
from: [DIS-093]
related: [DEC-053, DEC-060, DEC-100, DEC-101, DEC-139, DEC-140, DEC-141, DEC-143, DEC-144, DEC-150, DEC-159]
superseded_by:
---
# DEC-161: Mission of epic 6 - hepatic steatosis

## Context

The user (2026-12-02) opened a sixth research epic: training a hepatic steatosis (fatty liver)
diagnosis model. Epics 1 (upper-abdomen anatomy) and 3 (spot liver diseases) are the references, the
page is laid out by topic as for epics 5 and 7 ([DEC-140](DEC-140-epic-status-page-sections-per-topic.md),
page sections per topic), and a benchmark topic compares our model with other solutions and on public
datasets, as in epic 7 ([DEC-144](DEC-144-epic7-mission-gallbladder-diseases.md) rule 7, epic 7
mission). The user named two points of special interest: point A, benchmark (performance and
generalisation, with the four fatty liver sets epic 4 downloaded, and the Byra set's biopsy labels as
the gold standard), and point B, grading variability (steatosis grades in 261023 are a reader's
judgement, so two gradings of one sample can differ, more between labeling projects). Facts and options
are in [DIS-093](../discussions/DIS-093-epic6-hepatic-steatosis-mission-benchmark-grading-variability-topics.md)
(epic 6 mission discussion).

## Decision

1. **Mission.** A 2D B-mode model on dataset version 261023 that gives one steatosis grade score per
   image (grades 0 to 3, as labelled in 261023), for use as a reader's aid. Two claims: (a) it agrees
   with readers on datasource groups not seen in training; (b) its score separates the biopsy classes of
   the Byra set (rule 4). Not "diagnoses steatosis" from (a) alone.
2. **What the label means.** A steatosis grade in 261023 is the reader's judgement of the grade from
   the image, not a biopsy or a fat measurement. Two gradings of one sample may differ; this is point B,
   grading variability (rule 7).
3. **Labels.** Sample-label index v2 ([DEC-101](DEC-101-group-skip-and-sample-label-index-v2.md),
   labeling-group skip) read by the existing presence policies, with the steatosis grade rules of
   [DEC-060](DEC-060-first-presence-policies-of-261023.md) section 3 (grade gap, the state
   `positive_grade_mismatch`) until the grading variability topic decides otherwise. An unknown pair is
   never a negative.
4. **Byra set held out.** The Byra set (55 patients, 550 images, a biopsy-based class and a fat value
   per patient, [dataset record](../../docs/datasets/public/byra-fatty-liver.md)) is an external test
   set of the research version of the model: never used for training, model selection, threshold
   choice or calibration. A later product version may train on it only by a new DEC.
5. **Other public sets.** BEHSOF (clinical NAFLD label per image) is a second external test set, under
   the same rule as Byra. The Bangladesh set (classes normal, benign, malignant, not fat grades) is not
   a steatosis benchmark. The Kaggle upload (normal, mild, severe; no stated source) is reported only,
   marked low trust ([DEC-141](DEC-141-epic4-fatty-liver-public-sets-common-box.md) point 5, licence
   and trust). Training uses 261023 only; a public set is never used for training without a new DEC.
6. **Match the public sets to 261023 first.** Before any benchmark result, every image of the four
   fatty liver sets is matched to the images of 261023 by fingerprint: `np_md5_c3` (the project's
   pixel hash) for exact copies, and the dHash (a perceptual hash, as epic 2's dedup uses) for near
   copies, reported apart. A 261023 sample that matches a Byra or BEHSOF image never enters epic 6
   training or validation, so the external test stays unseen; whether its whole datasource group
   follows is decided in the dataset preparation topic, from the match counts. The match result is
   saved as a new table in `derived/` of `261023_plain` ([DEC-053](DEC-053-table-naming-and-preservation.md),
   tables are never changed once written) and is fed into the data catalog of epic 8 later
   ([DEC-159](DEC-159-epic8-catalog-protocol.md), catalog protocol).
7. **Topics.** Seven topics, each settled in its own consult session, with the epic 1 and epic 3 answers
   as references (DIS-093 Table 4): model task definition; dataset preparation and splitting; metrics;
   training model choice; optimisation (board labels as in DEC-140); benchmark (`topic-bench`, as in
   epic 7); and grading variability, a new topic with board label `topic-gradevar` (how training,
   validation and test handle gradings that differ). A first count of the steatosis grades on index v2
   comes before them.
8. **Provisional bar.** None yet. The metrics topic sets the bar on 261023 test groups, and the
   benchmark topic says what is reported on Byra (expected: AUC with a 95% interval per patient, and a
   plot of score against the Byra fat value). Epic 3's numbers
   ([DEC-100](DEC-100-epic3-mission-spot-liver-diseases.md) rule 4) are the starting proposal for the
   261023 bar; Byra has 55 patients, so any bar on it has a wide interval.
9. **Board.** Label `epic6`; milestone m-1 (train on dataset 261023) fits; no new milestone. Page:
   `research_notes/epics/epic6-hepatic-steatosis.md`; terms file:
   `docs/glossary/epic6-hepatic-steatosis.md` (none yet).

The user accepted this decision on 2026-12-02 ("ok" to the proposal in DIS-093, with the
Bangladesh set dropped and the Kaggle upload reported only), and added rule 6: match the public sets
to the 261023 datasources by `np_md5_c3` fingerprint, save the result and feed it into the epic 8
catalog later.

## Consequences

- Epic 6 does not depend on the verdicts of epics 1, 3, 5 or 7; it reuses their methods and code.
- [Epic 4](../epics/epic4-public-ultrasound-datasets.md) (public ultrasound datasets) serves epic 6
  with the four fatty liver sets of DEC-141 (fatty liver sets in the common box public folder).
- Steatosis is the diffuse liver label with the most positives (strict_v1, index v1: grades 1, 2 and 3
  have 7,053, 1,426 and 99 positive samples), but grade 3 is rare: a per-grade bar on grade 3 may not
  be possible. The first count checks this.
- Any topic DEC that departs from rules 1 to 8 needs its own DEC.
