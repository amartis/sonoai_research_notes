---
id: DEC-168
title: Mission of epic 9 - a breast lesion outline and a malignancy score, trained on 261023 and public breast sets, tested on whole datasource groups not seen in training against biopsy-referenced classes
status: accepted
area: [training, datasets]
created: 2026-12-03
from: [DIS-096]
related: [DEC-053, DEC-060, DEC-063, DEC-066, DEC-100, DEC-101, DEC-108, DEC-112, DEC-117, DEC-140, DEC-141, DEC-142, DEC-143, DEC-144, DEC-150, DEC-159, DEC-161]
superseded_by:
---
# DEC-168: Mission of epic 9 - breast ultrasound diagnosis

**Status: accepted.** Drafted by a research assistant session (`/assist`) on 2026-12-03 and accepted
by the user the same day ("I accept the decisions you made"), with two directions: the epic goes on
to train its own model, and the human-reader line of rule 10 is wanted. The bar of rule 7 stays
provisional until the metrics topic sets it; lines marked "Assumption" are the session's.
The acceptance does not cover three data actions, each of which still needs the user's ok: the
download of BrEaST (rule 5), unpacking an archive of a public set, and writing a table in `derived/`
(rules 3 and 4).

**Words.** At acceptance the wording was moved to the glossary's terms, with no change of meaning.
"Datasource" (one origin of images; a public set is one datasource) and "datasource group"
(datasources joined because they share an image; the unit that a split keeps whole) are terms of
the global glossary (`docs/glossary/global-glossary.md`). "Source class" and "human reader" (a
physician who interprets a breast ultrasound examination or image; not the training reader of the
code) are epic 9 terms (`docs/glossary/epic9-breast-ultrasound-diagnosis.md`).

## Context

The user (2026-12-03) opened a ninth research epic: "the whole point of epic 9 is breast ultrasound
diagnosis", with five topics of interest (other diseases, the most use of dataset version 261023
and of public datasources, ambiguity, benchmarking, and what is unique here). Facts and options are
in [DIS-096](../discussions/DIS-096-epic9-breast-ultrasound-diagnosis-mission-data-sources-reference-standard-benchmark-topics.md)
(epic 9 mission discussion). The three that shape this decision:

- 261023 holds 2,958 breast samples from one labeling project in 8 datasource groups: 2,512 with a
  tumor outline, 140 with an abscess outline, 283 answered "no breast disease". Its labelers gave no
  benign or malignant label and no BI-RADS category (Breast Imaging Reporting and Data System, the
  graded report category for breast imaging).
- In 5 of the 8 datasource groups the source class (rule 2: the class the datasource states) can
  be read for 1,449 samples (benign 834, malignant
  482, normal 133), and at least one datasource group is a copy of a public set (BUSI).
- The public sets downloaded under epic 4 (public ultrasound datasets) carry the diagnosis labels,
  one of them (BUS-BRA: 1,875 images, 1,064 patients) with a biopsy result and a BI-RADS category
  per case.

## Decision

1. **Mission.** A 2D B-mode model that, for a breast ultrasound image, outlines the lesion and gives
   one malignancy score for it (benign against malignant), for use as an aid to the human reader (the physician who interprets the examination). Two claims:
   (a) the malignancy score separates biopsy-referenced benign from malignant lesions on whole datasource groups not seen in training (rule 6); (b) the outline agrees with the human-drawn outlines (this project's labelers, a public set's
   annotators) on whole datasource groups not seen in training. Not "diagnoses breast cancer": the score is tested against the class a datasource gives, on retrospective image collections.
2. **Three label layers, kept apart.** (i) The labels of 261023 (tumor outline, abscess outline,
   "no breast disease") are this project's labelers' reading of the image. (ii) The **source class**
   (benign, malignant or normal, as the datasource of an image states it, in its folder naming or its metadata file) is not a
   project label; each datasource's reference standard (biopsy, follow-up, a human reader's
   judgement, or not stated) is recorded with it. (iii) A BI-RADS category, where a datasource gives one, is a human reader's graded judgement. No layer is rewritten from another. Where two layers disagree on
   a sample (142 samples of 261023 in Table 2 of DIS-096, the epic 9 mission discussion), the
   reference standard and reader ambiguity topic (rule 8) decides.
3. **Training data: 261023 and admitted public sets.** Epic 9 may train on the breast samples of
   261023 together with public breast sets that the dataset preparation topic admits, one by one,
   with its licence, reference standard and match result. This departs from "training uses 261023
   only" of the earlier training epics (rule 8 of [DEC-144](DEC-144-epic7-mission-gallbladder-diseases.md),
   the epic 7 mission; rule 5 of [DEC-161](DEC-161-epic6-mission-hepatic-steatosis.md), the epic 6
   mission), for this epic only. Reasons: the labelers of 261023 gave no malignancy label; the
   breast groups of 261023 are partly public sets already; published results fall from a mean AUC
   (area under the receiver operating characteristic curve) of 0.801 inside one public set to 0.719 across public sets (DOI 10.3390/diagnostics16101537). The source class of 261023 samples becomes usable only
   as a new table in `derived/` of `261023_plain`
   ([DEC-053](DEC-053-table-naming-and-preservation.md), tables are never changed once written),
   written by a board task after the user's ok on its table list. Scraped Roboflow Universe breast
   data (epic 2) is not part of this mission; a later DEC may add it.
4. **Match before anything else.** Before any split, training run or benchmark, every image of the
   public breast sets is matched to the breast images of 261023 and to the other public sets by
   fingerprint: the project's pixel hash for exact copies and the dHash (a perceptual hash) for
   near copies, reported apart, as rule 6 of DEC-161 (the epic 6 mission: match public sets to
   261023 first) does for fatty liver. Datasources joined by a match form one datasource group (the wider joining rule of the data
   catalog: point 8 rule 4 of [DEC-154](DEC-154-epic8-data-model.md), the epic 8 data model). The match
   table is a new table in `derived/` and is fed into the data catalog of epic 8
   ([DEC-159](DEC-159-epic8-catalog-protocol.md), catalog protocol).
5. **A sealed external test set.** At least one public set with a biopsy or histology reference for
   its cases is sealed: never used for training, model selection, threshold choice or calibration.
   Which set is decided in the benchmark topic after the match. Proposed: BrEaST (256 patients, 5
   scanners, biopsy or follow-up for every case, CC BY 4.0, open on The Cancer Imaging Archive), if
   the match shows it is not inside 261023; it is not downloaded yet, and a download follows the
   rules of epic 4 ([DEC-141](DEC-141-epic4-fatty-liver-public-sets-common-box.md) and
   [DEC-142](DEC-142-epic4-disease-label-public-sets-common-box.md), public sets in the common box
   public folder) and the user's ok. BUSI is never a test set as published (19% copied images, no
   patient id; DIS-096 fact F3, public breast sets).
6. **The test unit is the datasource group, and patients stay together.** Each public set is one
   datasource, and rule 4 joins datasources that share an image into one datasource group. No
   datasource group is in two splits (train, val, test). Inside a datasource group that has patient
   ids, a patient is never in two splits. Proposed design for the dataset preparation topic: each
   datasource group with enough lesions of both classes is the test split once (leave one
   datasource group out), next to the sealed external test set of rule 5.
7. **Output and provisional bar.** Per image: a lesion outline and a malignancy score. Provisional
   bar (Assumption: this session's proposal, to be set by the metrics topic): on each held-out datasource group and on the sealed external test set, the AUC of the
   malignancy score against the source class is at
   least 0.85, with a 95% interval; specificity is reported at the threshold that gives a
   sensitivity of 0.95 on validation. The number comes from human readers, not from epic 3 (spot liver diseases): 15 human readers
   reached an AUC of 0.83 alone on 900 lesions (Mango 2020, DOI 10.2214/ajr.19.21872), and the best
   published transfer between public sets is 0.905. The outline is scored as in epic 3 (Dice), with
   no bar until the metrics topic sets one. Abscess (140 samples, 77% in one datasource group) and "lesion
   present against normal" (283 normals, 76% in one datasource group) are reported with no bar.
8. **Topics.** Seven topics, each settled in its own session, with the answers of epics 3, 6 and 7
   as references (Table 4 of DIS-096, the epic 9 mission discussion): model task definition and
   disease scope (`topic-task`); dataset preparation and splitting (`topic-data`); metrics
   (`topic-metrics`); training model choice (`topic-model`); optimisation (`topic-optim`); benchmark
   (`topic-bench`); and reference standard and reader ambiguity, a new topic with board label
   `topic-ambig`. Three data tasks come before them: a count record of the breast labels of 261023,
   an inventory of the downloaded public breast sets, and the match of rule 4.
9. **Disease scope in stages.** Stage 1 is the lesion outline and benign against malignant. Lesion
   types (cyst, fibroadenoma, carcinoma types, from the 99 histopathology categories of BUS-CoT and
   the 33 types of BrEaST) and a BI-RADS category output are a later stage, opened by a DEC of the
   task definition topic after the categories are counted.
10. **Benchmark.** Three comparisons, as an independent report (as rule 1 of
    [DEC-150](DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md), the
    epic 7 benchmark, does): published results on public sets under matching, duplicate-free
    splits; open-weight models run on machine01 only; and a human-reader line: the BI-RADS category that a public set's own human reader gave, scored
    against the same biopsy results as the model. Numbers of cleared
    products and reader studies are context only, since their test sets are private.
11. **Board.** Label `epic9`; milestone m-1 (train on dataset 261023; Assumption: it fits although
    its rule text does not name public training data). Page:
    `research_notes/epics/epic9-breast-ultrasound-diagnosis.md`; terms file:
    `docs/glossary/epic9-breast-ultrasound-diagnosis.md`.

## Consequences

- Epic 9 is the first training epic whose training data is not 261023 alone. The patient-data rules
  are unchanged: the 261023 part stays plain on machine01 only and leaves it as enc1 only; public
  sets follow [DEC-063](DEC-063-public-non-patient-datasets-root.md) (public sets have their own
  root) and DEC-141 (public sets in the common box public folder). How a mixed pool is read in a
  training run is a question of the dataset preparation topic.
- Uses [epic 4](../epics/epic4-public-ultrasound-datasets.md) (public ultrasound datasets: the five
  downloaded breast sets, and any further download) and [epic 8](../epics/epic8-data-catalog.md)
  (the data catalog: match relations and joined datasource groups). Reuses the methods and code of
  epics 3 and 7 (outline and image score), and does not depend on their verdicts.
- A licence of a public set binds any model trained on it. Commercial use of the public sets is
  still open (point 4 of [DEC-117](DEC-117-epic4-mission-public-ultrasound-datasets.md), the epic 4
  mission); until it is settled, epic 9's models are research models.
- The user accepted rule 3 on 2026-12-03, so the fallback (lesion finding on 261023 only, option A
  of DIS-096, the epic 9 mission discussion) is not taken.
- Any topic DEC that departs from rules 1 to 10 needs its own DEC.
