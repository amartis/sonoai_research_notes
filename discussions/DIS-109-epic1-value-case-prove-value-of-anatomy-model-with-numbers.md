---
id: DIS-109
title: Epic 1 value case - how to prove the value of the anatomy model with numbers
status: open
created: 2026-12-09
outcomes: [DEC-190]
related: [DEC-065, DEC-076, DEC-150, DEC-176, DEC-170, DIS-049, DIS-052, EXP-005]
---
# DIS-109: Epic 1 value case - how to prove the value of the anatomy model with numbers

Research assistant session (`/assist`, theory mode, scope: epic 1) of 2026-12-09, member dev02.
Epic 1 is the upper-abdomen anatomy segmentation epic (liver, kidney, stomach, gallbladder; mission
[DEC-065](../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md)).

## Question

The user asked to benchmark the trained epic 1 models against a public data set such as UltraBench 2
(a public benchmark of image encoders on ultrasound tasks, source [1]), or to propose something
better, without using samples that were in training. After a first plan (score the models on public
sets that have organ outlines) the user said: "The whole point of benchmarking is to prove value of
our model." So the question became: **which numbers prove the value of the anatomy model, and beside
which reference lines?**

Starting point: [EXP-005](../experiments/EXP-005-epic1-six-recipes-seed0.md) (epic 1, six recipes at seed 0). The best recipe, R4 (DINOv3 ConvNeXt-B
encoder with an MLP decoder), has on the test split of dataset 261023 (2,168 samples, 11 datasource
groups not in train or val) a mean Dice per organ of liver 0.907, kidney 0.910, gallbladder 0.838 and
stomach 0.618 (the score W1 of [DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md), epic 1 metrics: mean Dice over samples with the organ
present). No recipe meets the bar of DEC-065, mainly on W2 for the liver (W2 of DEC-076: share of
samples with the organ known absent where nothing is predicted; 0.584 against 0.90).

## Facts found

Eleven agents read records, code, public sources and tables. Numbers from tables are aggregates.

**F1. UltraBench 2 is a fine-tuning benchmark.** Each encoder is fine-tuned on a task's train split
(at most 1,000 examples, five seeds, 256 x 256 letterbox input) and tested on the same set's test
split; the metric is Dice without the background class [1]. Its abdominal segmentation tasks are AUL
(public liver set; liver and liver mass, 587 or 588 train and 147 test images) and Open Kidney
(public kidney set; capsule and regions, 411 train and 103 test). Best full fine-tuning results: AUL
liver 0.914 (DINOv3 ConvNeXt-L; ConvNeXt-B 0.908), Open Kidney capsule 0.853 (SAMUS; ConvNeXt-B
0.829), Open Kidney regions 0.487. No gallbladder or stomach outline task. A finished model scored
on those test splits is a different protocol from its tables.

**F2. AUL is inside our training data.** The data catalog (epic 8) shows that all 735 AUL images
are exact copies (same pixel hash) of images in 261023. Of the epic 1 samples, 567 in train and 101
in val are AUL images; none is in test. So AUL, and the AUL test split of UltraBench 2, cannot test
the epic 1 models as unseen data.

**F3. Public copies in the epic 1 splits.** Exact copies of public-set images: 2,110 train samples
(14.2%), 424 val samples (14.1%), 0 test samples (catalog; sets: AUL, BEHSOF, two Kaggle liver sets,
the Bangladesh fatty-liver set; the Byra set adds matches known from the epic 6 public image match
table). Ingested public sets with **zero** exact copies in 261023: URI-CAD (kidney outlines, 1,985
images), the Dhaka abdominal organ set (6,151 images, image-level organ classes), UIdataGB
(gallbladder images, 9,565) and the kidney stone set (8,376). Open Kidney is not downloaded (it needs
a registration by a person) and so is not matched.

**F4. The test split.** No pixel hash is shared between test and train or val. The 11 test groups
are 11 datasources; the three largest hold 66.1% of the test samples, the four smallest 5.1%. The
tables hold no origin information (no device, institution or country), so "11 independent clinical
sources" cannot be shown from them. Near-duplicate links (64-bit difference hash, distance at most
4) join 508 test images (23.4%) to train or val images, almost all in three groups (71%, 97% and
98% of their images). Near links are unspecific on liver images (the epic 6 public image match
record), so what they mean is open. From the per-group table of EXP-005, the R4 test Dice without
those three groups is liver 0.908, kidney 0.916, gallbladder 0.831, stomach 0.607 (point values,
this session's arithmetic): the near-linked groups do not lift the score.

**F5. Per-group results (EXP-005, R4).** Worst test group: liver 0.836 (n = 181), kidney 0.819
(n = 59), gallbladder 0.766 (n = 12). Every liver and kidney test sample sits in a group with Dice at
least 0.80; for the gallbladder 84% of samples do. W2 for the liver stays low with small false
regions forgiven (0.703 at a 1% area floor). The record has no paired interval between recipes, no
boundary metric and no organ detection sensitivity.

**F6. A human reference from our own labels.** Images outlined twice in 261023:

| Organ | Pair set | n pairs | Mean Dice (95% confidence interval) | R4 test Dice (95% confidence interval) |
|---|---|---|---|---|
| Liver | same labeling project | 36 | 0.895 (0.876 to 0.913) | 0.907 (0.877 to 0.928) |
| Kidney | same labeling project | 13 | 0.889 (0.853 to 0.919) | 0.910 (0.873 to 0.923) |
| Stomach | same labeling project | 6 | 0.698 (0.622 to 0.765) | 0.618 (0.391 to 0.750) |
| Gallbladder | same labeling project | <5 | 0.891 | 0.838 (0.803 to 0.883) |
| Liver | two labeling projects | 98 | 0.911 (0.904 to 0.918) | as above |
| Kidney | two labeling projects | 98 | 0.912 (0.904 to 0.920) | as above |

*Table 1. Dice between two outlines of the same image in dataset 261023 (percentile bootstrap over
pairs, 2,000 replicates), beside the R4 test Dice of EXP-005 (cluster bootstrap over datasource
groups). The two columns are on different images: a reference line, not a paired test. Pairs where
only one labeling has the organ are left out (liver 5, kidney <5, stomach <5 in the first set); the
labeling projects have no "absent" answer, so such a pair may mean "not labeled".*

The tables hold no labeler identity, so the first set is read as test-retest and the second set may
be one person, two persons or a pre-label. Most pairs are train images. For the stomach the human
repeat Dice equals the 0.70 bar of DEC-065.

**F7. Published human lines.** Open Kidney reports two sonographers (at least 30 years of
experience) against each other on 50 images: Dice 0.93 for the kidney capsule (0.48 cortex, 0.54
medulla, 0.82 central echogenic complex), and each against themself 0.95 and 0.96 [2]. Its released
data holds both sonographers' outlines for all 514 images; licence CC BY-NC-SA, registration needed.
No two-reader Dice for liver, gallbladder or stomach outlines on 2D ultrasound was found.

**F8. What a cleared product showed.** The 510(k) summary K253366 (GE LOGIQ Fortis, summary dated
2026-01-07) tests an abdominal view detection feature (aorta, kidney, liver or spleen or inferior
vena cava, gallbladder or bladder, pancreas, air) on 1,186 images of 49 subjects from one country,
with acceptance levels of 0.80 for accuracy, sensitivity, specificity and Dice; results: accuracy
94.8%, sensitivity 0.91, specificity 0.98, Dice 0.82, no confidence intervals; the summary does not
say on which structure the Dice is computed, nor how many readers set the reference [3]. K231966 (GE
LOGIQ E10, automatic kidney measurement): 30 patients, 2 sites, acceptance above 80% (long view),
result 96.45% length accuracy and 0.35 cm mean absolute error; "accuracy" is not defined [4]. The FDA
draft guidance on AI-enabled device software (2025-01-07, "Draft - Not for Implementation") asks for
test data independent of training data ("sampled from completely different clinical sites"), says
one site is generally not appropriate and three geographically diverse sites may be, and asks for
subgroup analysis by site and equipment, confidence intervals for every estimate, and independent
annotators with stated qualifications [5].

**F9. Guidance on metrics.** Metrics Reloaded: an overlap metric with a boundary metric, per-image
aggregation, confidence intervals, and the reference's own reader variability reported [6]. The
CLAIM 2024 checklist asks for the annotators' number and qualification, reader variability, external
testing and failure analysis [7].

**F10. Work saved.** An earlier labeling project of 261023 showed pre-drawn AI drafts with a human
verdict on 3,933 tasks: unchanged 42.4%, almost correct 8.5%, changed 49.1% (model not recorded;
labeling quality record of 261023). A published study reports 34.1% less annotation time with model
pre-annotation (liver masses, 6 users) [8].

**F11. What the records say the model is for.** DEC-065: "The model is the goal and also a test of
the whole path"; a later use of its organ masks is "not in this mission". Two journal notes on market
strategy (2026-12-01 and 2026-12-02) recommend an abdominal ultrasound assistant with organ
recognition; no decision or task follows from them. Epic 10 (kidney findings) names the kidney outline
of epic 1 as something it uses. The bar of DEC-065 is "our choice for a first model, not taken from
literature".

**F12. Open-weight models.** UltraSam was trained on AUL and Open Kidney; SAMUS on no abdominal
set; MedSAM needs a box prompt (sources in the session report; not re-read at the source).

## Options considered

- **A. Score the frozen models on public outline sets (the first plan).** Answers "does it hold on
  unseen data" for liver and kidney only. With F2, its liver set (AUL) is not unseen. Kept as one
  claim among six, with other sets.
- **B. UltraBench 2 as designed** (fine-tune our encoder per task). Tests the encoder, not the
  model; costs about 15 runs per recipe; AUL is in our training data. Later, if encoder ranking
  becomes a goal.
- **C. A value case** (chosen for the proposal): several claims, each a number beside a reference
  line that a reader already trusts: a human reader, the level a cleared product showed, other
  models on the same images, data never seen. Start with what exists.
- **D. A challenge with a hidden test set.** None found for abdominal 2D ultrasound with an open
  leaderboard.

## Conclusion

Proposed as [DEC-190](../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md) (epic 1 value case): six claims with reference lines, in three stages, with AUL
excluded as a test set and kept as a second-reader line for the liver. Board tasks carry stage A
and the code of stage B; the choice of public test sets and the studies that need people wait for
the user.

## Open questions

1. Who must be convinced (a buyer or partner, a journal, a regulator, the team itself)? It sets
   which claims lead.
2. The kidney outline test: URI-CAD (zero exact copies, downloaded) is the sealed external test set
   of epic 10 (rule 6 of [DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md), epic 10 mission); the epic 1 page names no relation to it. Open
   Kidney needs the user's registration and has a non-commercial licence.
3. What the near-duplicate links between test and train or val images mean (F4).
4. Whether the tables can ever show the origin of the 11 test groups, or a person has to say it.
5. Labeler time for a planned second read with accept-or-edit verdicts.

## Sources

Each entry: its number within the group, then in bold the number cited in the text. Sources [1] to
[5] were re-read as PDF text on 2026-12-09; [6] to [8] were read through a fetch tool that
summarises pages and are to be re-read before outside use.

1. **[1]** Radhachandran A, Tupper A, Gagné C, Speier W. UltraBench 2: towards robust evaluation of
   vision foundation models on ultrasound. arXiv:2609.28610v2. https://arxiv.org/abs/2609.28610
   (Tables 2 and 7).
2. **[2]** Singla R et al. The paper of the Open Kidney ultrasound data set. arXiv:2206.06657.
   https://arxiv.org/abs/2206.06657 (Tables 3 and 4; section 4.2 for the licence).
3. **[3]** FDA 510(k) summary K253366, LOGIQ Fortis.
   https://www.accessdata.fda.gov/cdrh_docs/pdf25/K253366.pdf (pages 9 to 11).
4. **[4]** FDA 510(k) summary K231966, LOGIQ E10.
   https://www.accessdata.fda.gov/cdrh_docs/pdf23/K231966.pdf (pages 7 and 8).
5. **[5]** FDA. Artificial Intelligence-Enabled Device Software Functions: Lifecycle Management and
   Marketing Submission Recommendations. Draft guidance, 2025-01-07.
   https://www.fda.gov/media/184856/download (pages 17, 22, 24 to 26).
6. **[6]** Metrics Reloaded (recommendations for image analysis validation). PMC11182665; authors
   and journal not checked in this session.
7. **[7]** Checklist for Artificial Intelligence in Medical Imaging (CLAIM), 2024 update; authors and
   DOI not recorded in this session.
8. **[8]** SAMUSA, MICCAI 2025. https://papers.miccai.org/miccai-2025/0805-Paper3015.html
