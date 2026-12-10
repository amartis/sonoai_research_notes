---
id: DIS-108
title: Epic 10 - a labeler's answers on the five kidney finding labels, what the label tables say about them, and what follows for the reference standard topic
status: open
created: 2026-12-09
outcomes: [DEC-192, DEC-195, DEC-196]
related: [DIS-097, DEC-170, DEC-172, DIS-105]
---
# DIS-108: Epic 10 - a labeler's answers on the five kidney finding labels

## Question

Rule 3 (label layers) of [DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md)
(the epic 10 mission, kidney disease ultrasound diagnosis) keeps the label `nephritis` under its own
name until the labelers have said what it meant, and no written instruction to the labelers survives.
[TASK-422](../../backlog/tasks/task-422%20-%20Decide-epic-10-questions-for-the-labelers-of-the-five-kidney-finding-projects-what-nephritis-meant-how-hydronephrosis-stone-cyst-and-carcinoma-were-judged-what-an-absent-answer-means-DEC-170.md)
(questions for the labelers of the five kidney finding projects) listed nine questions. The user
brought the answers of the labeler lbld01 on 2026-12-09: answers to questions 1 to 7, none to
questions 8 and 9. This record keeps the answers, sets each against what the label tables of project
dataset 261023 show, and lists what follows for the reference standard and reader ambiguity topic of
epic 10
([TASK-429](../../backlog/tasks/task-429%20-%20Decide-epic-10-reference-standard-and-reader-ambiguity-what-nephritis-is-the-label-layers-ordered-severity-pairs-B-mode-cannot-separate-contested-crops-DEC-170.md),
the decision task of that topic). Nothing is decided here.

## The labeler's answers

| Question of TASK-422 (questions for the labelers) | Answer of the labeler lbld01 (as given to the user) |
|---|---|
| 1. `nephritis`: which appearance was outlined (raised brightness of the parenchyma, a lost border between cortex and medulla, swelling, a small kidney)? A disease named in a report, or what the labeler saw? | "I referred to all signs. Small kidney is the progressed stage of nephritis." |
| 2. Why is `nephritis` drawn on 58% of the hydronephrosis crops (741 crops): the thinned parenchyma around a dilated collecting system? | The whole kidney is marked with `nephritis` if it is present; that makes sense because nephritis is a diffuse kind of disease |
| 3. Did the labelers see a report, a diagnosis word or the name of the image's origin while labeling? | No |
| 4. Hydronephrosis: only the dilated area outlined? A slightly open renal pelvis outlined or answered absent? Any severity in mind? | Only the dilated area was outlined; dilated calyces are outlined too; a slightly open renal pelvis was outlined; no severity in mind |
| 5. Stone: what was required (a bright focus with a shadow)? Bright foci with no shadow outlined? One outline per stone? | Bright foci with no shadow were outlined, because a small stone may have no shadow; one outline per stone was the aim, and stones close together may have been outlined together |
| 6. Cyst: were cysts next to the renal pelvis, cysts with solid parts and polycystic kidneys labeled as cyst? | Next to the renal pelvis: no such case found. Cysts with solid parts: marked `renal_carcinoma`, "which should carry the meaning of renal tumor". Polycystic kidneys: cysts scattered and close together were labeled together, separated cysts one by one |
| 7. Carcinoma: diagnosis known from pathology or judged from the image? Where did benign solid masses (angiomyolipoma) go? | Judged from the image; angiomyolipoma was also labeled `renal_carcinoma` |
| 8. The absent answers: given after looking for that finding, or by default? | No answer on 2026-12-09; answered on 2026-12-10, see below |
| 9. Contested crops (two labeling tasks of one crop disagree; 319 for `nephritis`): which answer should count? | No answer on 2026-12-09; answered on 2026-12-10, see below |

Table 1. The nine questions of TASK-422 (questions for the labelers) and the answers of one labeler,
shortened; the user passed them on in the assist session of 2026-12-09. Whether the labeler can give
new labels (a hydronephrosis grade, a second read, new disease types) and at what cost, the point
added to TASK-422 on 2026-12-04, was not asked.

## What the label tables say about the answers

Counted on 2026-12-09 by a script of an analysis agent on project dataset 261023 (sample-label index
v2, presence policies strict_v1 and loose_v1, posrich_v1 worked out in memory, and the label tables
for how an answer is stored); one run, not repeated by a second person. The counts reproduce the 741
crops with hydronephrosis and `nephritis` and the 319 contested `nephritis` pairs of the kidney count
record ([kidney_e10_counts](../datasets/261023/kidney_e10_counts.md)). Earlier numbers come from that
record and from the outline geometry record
([kidney_e10_outline_geometry](../datasets/261023/kidney_e10_outline_geometry.md)).

**Answer 2 (the whole kidney is outlined) agrees with the outlines.** The `nephritis` outline has
1.016 times the area of the kidney outline (median, n = 1,495 crops), and on 687 of the 741 crops
(92.7%) with both findings the hydronephrosis outline lies inside a `nephritis` outline that covers
the whole kidney (outline geometry record, Tables 4 and 7).

**Answer 2 does not explain how often the two labels meet.** It says where the outline is drawn, not
why a kidney with hydronephrosis so often gets `nephritis` too. Table 2 shows that the link holds
inside datasource groups.

| Other finding X | Kidney crops with both labels known | `nephritis` rate when X is positive | `nephritis` rate when X is negative | Odds ratio, all crops pooled | Odds ratio inside datasource groups (95% confidence interval) | Datasource groups that count |
|---|---|---|---|---|---|---|
| hydronephrosis | 9,760 | 741 of 1,258 (58.9%) | 755 of 8,502 (8.9%) | 14.7 | 18.1 (13.9 to 23.6) | 17 |
| carcinoma (`renal_carcinoma`) | 9,768 | 86 of 143 (60.1%) | 1,417 of 9,625 (14.7%) | 8.74 | 13.6 (8.6 to 21.4) | 13 |
| stone | 9,734 | 430 of 1,867 (23.0%) | 1,068 of 7,867 (13.6%) | 1.90 | 2.40 (1.91 to 3.03) | 16 |
| cyst | 9,774 | 56 of 299 (18.7%) | 1,448 of 9,475 (15.3%) | 1.28 | 1.06 (0.71 to 1.58) | 15 |

Table 2. `nephritis` against each other kidney finding on the kidney crops of 261023 (loose_v1; a
kidney crop carries a finding or a kidney outline; both labels known, positive or negative). The
odds ratio inside datasource groups is the Mantel-Haenszel common odds ratio over datasource groups
with the Robins-Breslow-Greenland variance; a datasource group with an empty margin does not count,
so 13 to 17 of the 48 datasource groups carry it. On the kidney crops where the four other findings
are negative, `nephritis` is positive on 635 of 6,849 (9.3%).

Among the 10 datasource groups with at least 10 hydronephrosis crops, the `nephritis` rate on
hydronephrosis crops runs from 0% to 100%, and in four of the 10 every kidney crop carries
`nephritis`, with and without hydronephrosis (11 to 209 hydronephrosis crops per group). In those
four datasource groups the label does not differ from crop to crop.

**Question 8 (absent answers), from the tables.** In the own labeling project of each finding, an
absent answer is a value the labeler clicked on that task (Table 3). Whether the labeler looked for
the finding before clicking cannot be read from the tables: the time spent per labeled task and the
annotator are not in the tables read.

| Labeling project | Labeled tasks | With an outline | With the absent value clicked | Skipped only | Submitted empty |
|---|---|---|---|---|---|
| own project, stone | 10,448 | 1,859 | 8,586 | <5 | 6 |
| own project, `nephritis` | 10,448 | 1,406 | 8,218 | 819 | 6 |
| own project, hydronephrosis | 10,448 | 1,255 | 9,179 | 10 | 8 |
| own project, cyst | 10,448 | 347 | 10,094 | <5 | 7 |
| own project, carcinoma | 10,448 | 140 | 10,295 | <5 | 10 |
| multi-finding outline project | 880 | 496 | 294 ("no disease") | 87 | <5 |
| choice check project | 4,239 | none (no outlines) | none (no such value) | 23 | 0 |

Table 3. How the answers of the kidney labeling projects are stored (labeled tasks; a task can fall
in two columns, so a row does not add up exactly). In the choice check project a task shows one list
of tags for the organ (for the kidney: the five findings and 21 anatomy tags) and a finding is absent
only by not being ticked, which the presence policies call an open negative; the own projects and
the multi-finding outline project give closed negatives.

**Question 9 (contested crops), from the tables.** Of the 319 contested `nephritis` pairs, 310 are
an outline in the multi-finding outline project against a tag not ticked in the choice check project
(an open negative). The other 9 have a closed absent answer on one side (the choice check project
giving the finding against "no disease" in the multi-finding outline project, or two tasks of the
own project). On the about 780 crops that both projects answered, the multi-finding outline project
gives `nephritis` on about 417 (310 contested and about 107 where both give it; my arithmetic from
Tables 2 and 10 of the kidney count record), so the choice check project ticked `nephritis` on about
a quarter of the crops where the other project outlined it.

## Answers to questions 8 and 9 (2026-12-10)

The user brought the labeler lbld01's answers on 2026-12-10, after a notebook had shown up to three
example crops per case for stone and `nephritis`. The cases and their names are the notebook's.

| Case | Answer of the labeler lbld01 (shortened) |
|---|---|
| Question 8, case 1: "absent" clicked for the finding | Nothing found on the examples; "It was not habitual 'no'" |
| Question 8, case 2: "no disease" clicked for the kidney | Nothing found; a real closed answer |
| Question 8, case 3: "checked" clicked, finding not marked | Take the crops where the tick-list task and the outlining task agree; ignore those where they do not |
| Question 8, case 4: left blank, another finding marked | Skip; 4 crops |
| Question 8, case 5: left blank, no finding marked | Skip; 78 crops and no outline; may be relabeled later |
| Question 8, case 6: skipped | Not kidney images; skip in training |
| Question 9, case 1: given against a clicked "absent" | Confusing as a diagnosis; skip |
| Question 9, case 2: given against a blank, other finding marked | Skip: `nephritis` 35 crops; stone 13 crops ("stones are right, but usually accompanied with other disease") |
| Question 9, case 3: given against a blank, nothing marked | Skip: `nephritis` 275 crops (diagnostic confusion); stone 40 crops |

Table 4. The labeler's answers to questions 8 (absent answers) and 9 (contested crops) of TASK-422
(questions for the labelers). The crop counts are those the labeler read in the notebook; for
question 8 the finding they belong to was not said.

The user added a suggestion: label the skipped crops with the trained model and compare, and keep the
list of skipped crops for the next relabeling session. What the model is compared with was cut off in
the message.

Limits: the answers on cases 1 and 2 rest on three example crops per finding out of thousands, and
on the labeler's own account of the labeling. The answer on case 6 does not fit the kidney outlines drawn
on most of those crops; the user's reading, "too poor for a diagnosis, good enough for an outline", does
(rule 3 of [DEC-192](../decisions/DEC-192-epic10-absent-and-contested-answers-relabeling-list.md), absent
and contested answers and the relabeling list, accepted on 2026-12-10).

## Check of rule 3 of DEC-192: what the skipped crops hold (2026-12-10)

Rule 3 of DEC-192 (absent and contested answers and the relabeling list) leaves a kidney crop out
whole when the task of any kidney finding was skipped. The user asked for a check before changing it.
One analysis agent read the tables on 2026-12-10 (presence policy `strict_v1`, sample-label index v2;
the counts of DEC-192 reproduce: 806 skipped crops in 814 pairs, 53 of 354 cyst positives on them).

| Finding | Task skipped (pairs) | Positive | Closed negative | Unknown |
|---|---|---|---|---|
| stone | 1 | 15 | 790 | 1 |
| `nephritis` | 798 | 6 | 2 | 798 |
| hydronephrosis | 10 | 2 | 793 | 11 |
| cyst | 1 | 53 | 751 | 2 |
| carcinoma | 4 | 0 | 802 | 4 |

Table 5. The state of each kidney finding on the 806 crops with a skipped kidney finding task
(`strict_v1`). Two crops have two skipped findings.

| | Cyst positives left out by rule 3 | Cyst positives that stay |
|---|---|---|
| Crops | 53 | 299 |
| Datasource groups | 5 | 22 |
| Largest datasource group's share | 0.87 | 0.45 |
| Cyst outlines per crop, median | 1 | 1 |
| Cyst area ratio, median (quartile 1 to 3) | 0.158 (0.114 to 0.181) | 0.124 (0.096 to 0.148) |
| Stone, hydronephrosis or carcinoma positive on the same crop | 1 (2%) | 179 (60%) |

Table 6. The cyst positives on skipped crops against those that stay after rules 2 to 4 of DEC-192
(2 further cyst positives are contested or blank). The area ratio is the area of the cyst outlines
over the area of the kidney outlines on the same crop. Mann-Whitney U test for the area ratio:
p = 0.00015, not adjusted for the datasource group, so it may be an effect of the one large group.

- On all 53 left-out cyst crops the skipped task is the `nephritis` task (on 2 also the
  hydronephrosis task), and every one has a kidney outline.
- Datasource groups with at least 10 and at least 25 cyst positives: 5 and 4 over all 354, 4 and 2
  without the left-out crops.
- Among kidney crops with a `nephritis` answer or skip, the task was skipped on 53 of 354 cyst
  positives (15.0%) and on 743 of 10,522 crops with a closed cyst negative (7.1%). Pooled odds ratio
  2.32; Mantel-Haenszel odds ratio over 24 datasource groups 13.2 (95% confidence interval 6.6 to
  26.2, Robins-Breslow-Greenland variance). Inside a datasource group a skip goes with a cyst; the
  skips also sit in groups where cysts are rare, which is why the pooled ratio is smaller.
- The 15 stone positives on skipped crops lie in 7 datasource groups and follow no single group.

Reading: the guess "kidneys with many or large cysts" is not supported (one outline per crop in both
sets). What the rule removes is mostly crops of one datasource group on which a cyst is the only
finding among stone, hydronephrosis, carcinoma and cyst: 52 of the 172 such crops (30%). The
proposal that follows is [DEC-196](../decisions/DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md) (a skipped task leaves out that finding only; accepted by the user on 2026-12-10).

## Reading (the analyst's, nothing decided)

1. **`nephritis` is an appearance, not a disease.** The labeler marked a kidney whose parenchyma
   looked diseased as a whole, by any of four signs (brighter parenchyma, a lost border between cortex
   and medulla, swelling, a small kidney), with no report (answers 1 and 3). The four signs span an
   early and a late stage, so the label mixes them. This is what the
   [clinical study](../literature/epic10-kidney-ultrasound-clinical-study.md) (epic 10 literature
   study, Section C.2) calls diffuse renal parenchymal disease: a description that does not name a
   disease. The condition of rule 3 of DEC-170 (the epic 10 mission) is met as far as one labeler
   can meet it.
2. **`nephritis` is a label of the kidney, and it is not independent of the other findings.** Its
   outline is the kidney outline (answer 2), so it has no place of its own. Inside datasource groups
   it is 18 times more likely (odds) on a crop with hydronephrosis and 14 times on a crop with a
   `renal_carcinoma` outline (Table 2). The answers do not say why: the labeler may read the pressed
   parenchyma of a dilated kidney, or the kidney around a mass, as diseased. A model can score
   `nephritis` well by finding the dilation or the mass.
3. **`nephritis` differs by labeling project and by datasource group.** The choice check project
   ticks it on about a quarter of the crops where the multi-finding outline project outlines it, and
   in four datasource groups every kidney crop carries it. The agreement of 63.9% (Cohen's kappa
   0.23) of the kidney count record is mostly this difference between an outline and a tag not
   ticked. An open negative for `nephritis` is weak evidence that the appearance is absent.
4. **`renal_carcinoma` means a renal mass, not cancer.** It holds solid masses judged from the image,
   angiomyolipoma (a benign tumour) and cysts with solid parts (answers 6 and 7). Of the five label
   names this one claims the most that the label does not hold. One consequence is helpful: the pair
   "cyst with solid parts against carcinoma", which B-mode cannot separate (clinical study, Table
   6), sits inside one label and need not be separated.
5. **`nephrocystosis` holds simple cysts and polycystic kidneys.** Cysts close together share one
   outline (answer 6). No cyst next to the renal pelvis was noticed, so the pair "cyst next to the
   pelvis against a dilated system" was not judged knowingly; 31 crops carry cyst and hydronephrosis.
6. **Hydronephrosis has a low threshold and a drawing that suits the area ratio.** A slightly open
   renal pelvis is a positive, and no severity was in mind (answer 4). Published human readers may
   not call the mildest opening hydronephrosis, so a public set can differ at the low end (my
   reading, unverified). Only the dilated area with the calyces was outlined, which is the drawing
   an area ratio needs; the 52% of its variance that lies between datasource groups (outline
   geometry record, Reading) still stands, and no grade exists.
7. **Stone includes bright foci with no shadow.** The label is "a bright focus the labeler read as a
   stone" (answer 5). Sources for bright foci that are not stones were not found (clinical study,
   Section C.2), so how many such positives are wrong is unknown. The stone outlines are not small
   (median longest side 101.5 px, none under 18 px; outline geometry record, Table 5), which fits
   badly with "small stones with no shadow" unless the outline is drawn loosely or holds the shadow;
   that was not asked.
8. **All five labels are one reading of the image.** No report, no diagnosis word and no name of the
   image's origin was seen (answer 3). This is rule 1 of DEC-170 (the mission: not "diagnoses kidney
   disease"), now confirmed by the labeler.
9. **The sealed external test set can test two more labels than expected.** URI-CAD (the public set
   with findings read by two nephrologists; record `docs/datasets/public/uri-cad-kidney.md`) has two
   whole-kidney findings that are two of the labeler's four signs: poor corticomedullary
   differentiation (595 images) and hyper-echoic cortex (509). It also has complicated cyst (79
   images), angiomyolipoma (33) and solid renal mass (11), which together are close to what
   `renal_carcinoma` holds; solid renal mass alone was too few. "Complicated cyst" there may be
   wider than "cyst with solid parts", and the code names of that set are inferred, not stated by
   its authors.
10. **New labels on crops of 261023 can add little as new disease types.** Angiomyolipoma and cysts
    with solid parts lie inside the 144 `renal_carcinoma` crops and polycystic kidneys inside the 354
    cyst crops, so splitting them gives classes of far fewer than 144 and 354 crops (rule 10 of
    DEC-170, the mission: diagnosis types in stages). A hydronephrosis grade on a sample is the new
    label that would add something the tables lack.

## Proposals for the reference standard and reader ambiguity topic (nothing decided)

These go to TASK-429 (the decision task of that topic); the user decides there.

- **A. Meaning of each label in every report**, with the label names in the tables unchanged
  ([DEC-053](../decisions/DEC-053-table-naming-and-preservation.md), a table once written is not
  changed): `nephritis` is "diffuse parenchymal change, as the labeler saw it"; `renal_carcinoma` is
  "renal mass (solid, or a cyst with solid parts; angiomyolipoma included)"; `renal_calculus` is "a
  bright focus read as a stone, with or without a shadow"; `hydronephrosis` is "any dilation of the
  renal pelvis or calyces, a slight one included"; `nephrocystosis` is "cyst, polycystic kidneys
  included". The terms file of epic 10 gets these meanings.
- **B. `nephritis` stays a trained output with a score per image and no bar**, and gets no outline
  output and no outline score (readings 1 to 3). The alternative, dropping it as an output, would
  win if its score on crops with no hydronephrosis and no renal mass turns out near chance.
- **C. Negatives for `nephritis` are the closed negatives only** (8,273 crops under strict_v1 against
  11,392 with the open ones under loose_v1; kidney count record, Table 1), because the choice check
  project misses most of what the outline project gives (reading 3). For the other four findings
  the open negatives stay a choice of the dataset preparation topic.
- **D. Contested crops stay unknown** for training and for the bar, as loose_v1 treats them and as
  rule 2 of [DEC-172](../decisions/DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md) (epic 9: a
  disagreement between the label layers is unknown) does for breast; a second result with them as
  positives (posrich_v1) is reported beside it. This is question 9, which the labeler did not answer
  and which is a choice of the user, not of the labeler.
- **E. The `nephritis` score is also reported on the kidney crops with no hydronephrosis and no
  renal mass** (635 positives there under loose_v1 among crops with the four other findings
  negative), and the four datasource groups where every kidney crop carries it are named in the
  results as groups with no score of their own (reading 2 and 3; for the metrics topic).
- **F. Mapping to URI-CAD** (the sealed external test set; for the benchmark topic): `nephritis`
  against "poor corticomedullary differentiation or hyper-echoic cortex"; `renal_carcinoma` against
  "complicated cyst, angiomyolipoma or solid renal mass", after its code names are checked
  (reading 9).

## Conclusion

Open. The answers to all nine questions are recorded (8 and 9 on 2026-12-10, carried to DEC-192, absent
and contested answers and the relabeling list, accepted); the tables answer part of 8 and 9 (an absent answer is a clicked value in the own
projects; 310 of the 319 contested `nephritis` pairs are an outline against a tag not ticked).
Proposals C (closed negatives only) and D (contested crops) are settled by DEC-192, which widens C to
all five findings and turns D into "left out whole". Proposals A, B, E and F wait for the user in the
session of TASK-429 (reference standard and reader ambiguity topic of epic 10). On 2026-12-10 the user
confirmed that questions 8 and 9 are answered; TASK-422 (questions for the labelers) is in Review.
Proposals A, B and E are written as [DEC-195](../decisions/DEC-195-epic10-reported-meaning-of-kidney-labels-use-of-nephritis.md) (reported meaning of the five labels and the use of
`nephritis`; accepted by the user on 2026-12-10). Glossary: the epic 10 terms "diffuse parenchymal
change" and "renal mass" (rows T429-1 and T429-2 of the glossary proposals) are filed with the meanings
of Table 1 of DEC-195. Proposal F stays with the benchmark
topic ([TASK-428](../../backlog/tasks/task-428%20-%20Decide-epic-10-benchmark-the-sealed-external-test-set-whether-a-part-of-it-opens-for-new-types-comparable-published-numbers-open-weight-models-the-human-line-DEC-170.md), decide epic 10 benchmark).

## Open questions

- Who labeled: the tables read hold no annotator, so it is not known whether lbld01 labeled all five
  own projects, the multi-finding outline project and the choice check project, or whether the
  answers speak for other labelers too.
- Whether an absent answer was given after looking for the finding (question 8): the time spent per
  labeled task is not in the tables read; the Label Studio exports were not opened.
- Follow-up questions for the labeler, if the user takes them: (1) on a kidney with hydronephrosis or
  with a mass, what made you also mark `nephritis`; (2) does a stone outline hold the shadow, and how
  small was the smallest stone you outlined; (3) in the tick-list project, did you tick every finding
  you saw or only the main one; (4) could you grade hydronephrosis (none, mild, moderate, severe) on
  a sample of a few hundred crops and sort the 144 `renal_carcinoma` crops into solid mass,
  angiomyolipoma-like and cyst with solid parts, and how long would that take.
- A relation no epic page names: the `nephritis` outlines are a second drawing of the kidney by other
  labelers on about 1,500 crops, which could serve epic 1 (upper-abdomen anatomy) as a human line for
  the kidney outline. Reported, not acted on.
