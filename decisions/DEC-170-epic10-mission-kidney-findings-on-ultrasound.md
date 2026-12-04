---
id: DEC-170
title: Mission of epic 10 - one score and one outline per kidney finding, several findings per image, trained on 261023 and admitted public sets, tested on whole datasource groups and on a sealed public set read by other readers
status: accepted
area: [training, datasets]
created: 2026-12-03
from: [DIS-097]
related: [DEC-053, DEC-060, DEC-063, DEC-101, DEC-108, DEC-112, DEC-117, DEC-140, DEC-141, DEC-142, DEC-143, DEC-149, DEC-150, DEC-154, DEC-157, DEC-159, DEC-161, DEC-168]
superseded_by:
---
# DEC-170: Mission of epic 10 - kidney disease ultrasound diagnosis

**Status: accepted.** Drafted by a research assistant session (`/assist`, theory mode) on
2026-12-03 and accepted by the user on 2026-12-04 ("ok" to the session's three questions, each
asked with its recommendation as the default). The three answers: (1) this record is accepted, and
the bar of rule 8 stays provisional until the metrics topic sets it; (2) two data actions are
allowed, the download of URI-CAD to the common box public folder with unpacking there and reading
its label file, and the writing of one new match table in `derived/` of 261023 by the fingerprint
match of rule 5, which changes no existing table; (3) scraped Roboflow Universe kidney datasources
are admitted for training, never for testing (rule 4), and new labels by the user's labelers are
decided after the labelers have answered the questions of the labeler task (rule 10). Lines marked
"Assumption" are the session's. An
independent second opinion (one Opus agent that saw the draft and the evidence, not the session's
reasoning) changed rules 3, 4, 6, 7, 8, 10 and 11 the same day; DIS-097 (the epic 10 mission
discussion) lists what it found. The
acceptance covers no other data action: the download or unpacking of any further public set
(rule 4), a registration in the user's name (Open Kidney), and any other table written in
`derived/` each still need the user's own ok.

**Words.** "Datasource" (one origin of images; a public set is one datasource) and "datasource
group" (datasources joined because they share an image; the unit that a split keeps whole) are
terms of the global glossary (`docs/glossary/global-glossary.md`). "Kidney finding" (an
abnormality of the kidney seen on the image and marked by a reader of the image; not a diagnosis
of the patient), "finding-free kidney" and "area ratio" are epic 10 terms
(`docs/glossary/epic10-kidney-ultrasound-diagnosis.md`). "Human reader" (a physician or
sonographer who interprets an examination or image) is used as in epic 9 (breast ultrasound
diagnosis).

## Context

The user (2026-12-03) opened a tenth research epic: "the whole point of epic 10 is kidney disease
ultrasound diagnosis", with the direction to increase the diagnosis types, not decrease them. Facts
and options are in
[DIS-097](../discussions/DIS-097-epic10-kidney-ultrasound-diagnosis-mission-data-reference-standard-benchmark-topics.md)
(epic 10 mission discussion). The four that shape this decision:

- Dataset version 261023 holds 3,606 crops with at least one of five kidney findings, each an
  outline drawn by this project's labelers: stone 1,903, `nephritis` 1,507, hydronephrosis 1,268,
  cyst 354, carcinoma 144, in 40 datasource groups, of which the largest three hold 66%. About
  6,200 crops are finding-free kidneys. Nothing is graded, and no table has a patient key.
- 31% of the finding crops carry two or more findings, and a kidney outline from another labeling
  project sits on 99.6% of them.
- No label of 261023 and no public kidney set has a reference outside the image (CT, biopsy or a
  laboratory value). One credited public set carries finding labels read by two nephrologists
  (URI-CAD, 1,985 images).
- No public leaderboard has a kidney disease task, and no product with a US clearance diagnoses a
  kidney disease from ultrasound.

## Decision

1. **Mission.** A 2D B-mode model that, for an image that shows a kidney, gives one score for each
   kidney finding and an outline of each finding it reports, as an aid to the human reader. Three
   claims: (a) each finding score separates images with the finding from images without it on whole
   datasource groups not seen in training; (b) the same on a sealed public set whose findings were
   read by other human readers, for the findings that set holds in sufficient number (rule 6); (c) the outlines agree with the human-drawn outlines on
   whole datasource groups not seen in training. Not "diagnoses kidney disease": every score is
   tested against what readers of the image marked, on retrospective image collections.
2. **Several findings per image.** Each finding has its own score; an image may carry several. An
   "any finding" score is derived from them. This departs from the one-softmax task form of epics 3
   and 7 ([DEC-149](DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md),
   epic 7 task form), for this epic only. Reason: 1,112 of the 3,606 finding crops (31%) carry two
   or more findings. A sample is negative for a finding only where the presence policy says so; an
   unknown pair is never a negative (rule 3 of
   [DEC-161](DEC-161-epic6-mission-hepatic-steatosis.md), the epic 6 mission).
3. **Label layers, kept apart.** (i) The five finding outlines and the "absent" answers of 261023
   are this project's labelers' reading of the image. (ii) The findings a public set states are its
   own human readers' reading; each datasource's reference standard is recorded with it. (iii) A
   grade is a third layer; none exists today. No layer is rewritten from another. The label
   `nephritis` keeps its name and is not read as chronic kidney disease or as any other disease
   until the labelers of that labeling project have said what it meant. If they cannot be asked,
   the reference standard and reader ambiguity topic decides whether it stays a trained output; two
   findings of URI-CAD (poor corticomedullary differentiation, hyper-echoic cortex) are a possible
   outside check of what "diffuse" meant.
4. **Training data: 261023 and admitted public sets.** Epic 10 may train on the kidney samples of
   261023 together with public kidney sets that the dataset preparation topic admits, one by one,
   with its licence, reference standard and match result, as rule 3 of
   [DEC-168](DEC-168-epic9-mission-breast-lesion-diagnosis.md) (the epic 9 mission) does for breast.
   This departs from "training uses 261023 only" of epics 5 to 7, for this epic only. Reason: the
   direction to add diagnosis types, and types that 261023 lacks exist only in public sets.
   Candidates (DIS-097, the epic 10 mission discussion, Table 2): the downloaded stone set, the
   Dhaka abdominal organ set, Open Kidney (kidney compartments; needs a registration). None of them
   adds a trainable disease type: the stone set has stone only, Open Kidney has no disease label,
   and "abnormal" in the Dhaka set is not defined. **Answered by the user on 2026-12-04:**
   scraped Roboflow Universe kidney datasources (epic 2) may be admitted for training (never
   for testing) under the same one-by-one rule, once epic 2's kidney queries have run.
5. **Match before anything else.** Before any split, training run or benchmark, every image of the
   public kidney sets is matched to the kidney images of 261023 and to the other public sets by
   fingerprint (the pixel hash for exact copies, the dHash for near copies, reported apart), as
   rule 6 of DEC-161 (the epic 6 mission: match public sets to 261023 first) does. Datasources
   joined by a match form one datasource group (point 8 rule 4 of
   [DEC-154](DEC-154-epic8-data-model.md), the epic 8 data model). The match table is a new table in
   `derived/` ([DEC-053](DEC-053-table-naming-and-preservation.md), tables are never changed once
   written) and is fed into the data catalog of epic 8
   ([DEC-159](DEC-159-epic8-catalog-protocol.md), catalog protocol). The first question for the
   match: whether the datasource group that holds half of the stone crops is a copy of a public set.
6. **A sealed external test set.** One credited public set with finding labels is sealed: never
   used for training, model selection, threshold choice or calibration. Proposed: URI-CAD (1,985
   images, one per case, a kidney mask, 2 global and 9 local findings read by two nephrologists in
   consensus, CC BY-NC 4.0, open), if the match shows it is not inside 261023. It is not downloaded
   yet; a download follows the rules of epic 4
   ([DEC-141](DEC-141-epic4-fatty-liver-public-sets-common-box.md) and
   [DEC-142](DEC-142-epic4-disease-label-public-sets-common-box.md), public sets in the common box
   public folder) and the user's ok. The whole set stays sealed: its rare types are too few to train
   from (its own paper merged stone, angiomyolipoma, solid mass and two more into one "others"
   class). After the download, the findings are counted from the set's own label file and mapped to
   the five finding labels; a bar applies on the sealed set only to a finding with enough positives
   (the benchmark topic sets the number), and "any finding" is scored there only on findings that
   map to the five, with the set's other findings reported apart.
   The downloaded stone set is never a test set (no patient grouping, reference not stated,
   processed images).
7. **The test unit is the datasource group, and every group is tested once.** No datasource group
   is in two splits (train, val, test)
   ([DEC-108](DEC-108-epic3-split-test-and-validation-by-whole-groups.md), epic 3 split). Since
   261023 has no patient key, this is the only protection against one patient in two splits.
   Proposed design for the dataset preparation topic: folds over whole datasource groups, so that
   every datasource group with findings is in the test split once; a single test split of about 15%
   holds too few finding crops (13 to 82 per finding in the anatomy split of epic 1). The validation
   split of a fold comes from whole datasource groups inside its training groups. Because half of
   the stone crops lie in one datasource group and the largest three hold 66% of all finding crops,
   a score across datasource groups can measure the datasource instead of the finding (finding 2 of
   [DIS-094](../discussions/DIS-094-epic3-runs-r1-r4-what-the-scores-show-and-how-to-improve.md), what the four epic 3 runs show). So each result is also reported per datasource group,
   inside each datasource group that has positives and negatives, and with the largest stone group
   left out; and the match of rule 5 is done before the folds are fixed. At test time the model sees
   the image alone: a labeler's kidney outline is never an input, and a kidney outline model reused
   from epic 1 must not have been trained on a fold's test groups.
8. **Output and provisional bar.** Per image: five finding scores, the derived "any finding" score,
   and finding outlines. Provisional bar (Assumption: this session's proposal, to be set by the
   metrics topic): on the held-out datasource groups, as the mean over the folds of each fold's AUC
   (area under the receiver operating characteristic curve), an AUC of at least 0.85 with a 95%
   interval for each of hydronephrosis, stone and "any finding"; and sensitivity and specificity at
   the validation threshold, with the validation-minus-test check of
   [DEC-112](DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md) (epic 3 metrics),
   since in epic 3 an AUC near 0.88 stood next to a specificity of 0.44 to 0.67 (DIS-094, what the
   four epic 3 runs show). For the bar, "any finding" leaves out the crops whose only finding is
   `nephritis`. **The number 0.85 is weakly sourced:** the nearest published figures are an
   inside-set AUC of 0.874 for healthy against pathological (the URI-CAD paper, 5-fold
   cross-validation) and a pooled sensitivity of 0.89 and specificity of 0.85 over 31 studies (DOI
   10.1080/20565623.2026.2730711); neither is an AUC per finding across datasources. Cyst (354
   crops), carcinoma (144) and `nephritis` (meaning unknown) are output and reported with no bar.
   The outline is scored as in epic 3 (Dice), with no bar until the metrics topic sets one.
9. **Topics.** Seven topics, each settled in its own session (Table 3 of DIS-097, the epic 10
   mission discussion): model task definition and disease scope (`topic-task`); dataset preparation
   and splitting (`topic-data`); metrics (`topic-metrics`); training model choice (`topic-model`);
   optimisation (`topic-optim`); benchmark (`topic-bench`); reference standard and reader ambiguity
   (`topic-ambig`). Three data tasks come before them: a count record of the kidney labels of
   261023, the geometry of the finding outlines against the kidney outlines, and an inventory of the
   downloaded public kidney set. The match of rule 5 follows once the user has agreed to its table.
10. **Diagnosis types in stages; types are added, not removed.** Stage 1: the five findings of
    261023 and "any finding". Stage 2, opened by a DEC of the task definition topic: the kidney
    compartments of Open Kidney as outlines, and new disease types from the two routes that can
    really add them: new labels on crops of 261023 (for example angiomyolipoma, cyst with solid
    parts, polycystic kidney, a hydronephrosis grade on a sample; the user decides on this route
    after the labelers have answered the labeler task), and scraped Roboflow Universe
    kidney datasources, which the user admitted for training on 2026-12-04 (rule 4). The public sets found add no trainable
    disease type. The **area ratio** (the area of the hydronephrosis outline over the area of the
    kidney outline) is measured by a data task, since both outlines exist. A published index of
    the same kind orders the Society for Fetal Urology grades (mean 89.3, 83.9, 73.0 and 54.6 for
    grades I to IV in 1,207 kidneys, DOI 10.1155/2009/960490). In this project it becomes an output
    only after it is checked against grades that human readers give to a sample, because the
    labelers' outlines were not drawn to grade. Stage 3, which needs data the project does not have: chronic
    kidney disease with a laboratory reference, transplant kidney. A finding with too few samples
    for a bar stays an output and is reported.
11. **Benchmark.** An independent report (as rule 1 of
    [DEC-150](DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md), the
    epic 7 benchmark, does) with three comparisons: published results on public sets, with the
    split difference stated (the published URI-CAD numbers are inside-set numbers); open-weight
    models run on machine01 only; and a human line. No public kidney set ships the finding labels
    of several human readers, so the first human line is the agreement of this project's labelers
    over all crops of 261023 that two labeling tasks answered for the same finding; the contested
    crops (319 for `nephritis`, 62 for stone, 21 for hydronephrosis) are the disagreeing part of
    that base, not the base. A blinded second read of a sample by a human reader is the stronger
    line and needs the user's people. Published reader numbers (kappa 0.34 for the hydronephrosis
    grade between seven readers; 70% sensitivity for stone against CT) are context only.
12. **Board.** Label `epic10`; milestone m-1 (train on dataset 261023; Assumption: it fits, as for
    epic 9). Page: `research_notes/epics/epic10-kidney-ultrasound-diagnosis.md`; terms file:
    `docs/glossary/epic10-kidney-ultrasound-diagnosis.md`.

## When the epic is done

| Outcome | Shown by |
|---|---|
| A model with one score per kidney finding, trained under rules 2 to 7 | an experiment record per fold, with the configuration and the commit |
| Claim (a): finding scores hold on datasource groups not seen in training | AUC per finding with a 95% interval, as the mean over the folds, per datasource group and inside datasource groups, against the bar the metrics topic sets |
| Claim (b): finding scores hold on another institution's readers | the same scores on the sealed external test set, run once, for the findings it holds in sufficient number |
| Claim (c): outlines agree with human-drawn outlines | Dice per finding on the held-out datasource groups |
| The benchmark report | published numbers, open-weight models and the human line next to the model, as rule 11 |
| A decision on stage 2 | a DEC of the task definition topic that opens, or does not open, each stage 2 type |

*Table: when epic 10 is done (outcome, shown by). The bar itself is set by the metrics topic.*

## Consequences

- Epic 10 is the first training epic that gives several scores per image. The task code of epics 3
  and 7 is reused for the outline, not for the image score.
- Uses [epic 4](../epics/epic4-public-ultrasound-datasets.md) (public ultrasound datasets: the
  downloaded stone set, and any further download), [epic 8](../epics/epic8-data-catalog.md) (the
  data catalog: match relations and joined datasource groups) and
  [epic 1](../epics/epic1-upper-abdomen-anatomy.md) (upper-abdomen anatomy: the kidney outline, the
  model family). It does not depend on the verdicts of epics 3 and 7.
- Board task [TASK-056](../../backlog/tasks/task-056%20-%20Disease-tasks-for-crops-whose-organ-is-not-outlined-kidney-disease-projects.md) (disease tasks for crops whose organ is not outlined; Triage) started from
  the belief that the kidney finding crops have no kidney outline. An outline from another labeling
  project exists on 99.6% of them; the geometry task checks that the two agree in space.
- A licence of a public set binds any model trained on it, and URI-CAD is CC BY-NC. Commercial use
  of the public sets is still open (point 4 of
  [DEC-117](DEC-117-epic4-mission-public-ultrasound-datasets.md), the epic 4 mission); until it is
  settled, epic 10's models are research models.
- If the user does not accept rule 4, the fallback is stage 1 on 261023 alone, with the sealed
  external test set of rule 6 unchanged.
- Any topic DEC that departs from rules 1 to 11 needs its own DEC.
