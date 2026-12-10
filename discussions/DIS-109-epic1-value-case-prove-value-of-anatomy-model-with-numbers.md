---
id: DIS-109
title: Epic 1 value case - how to prove the value of the anatomy model with numbers
status: concluded
created: 2026-12-09
outcomes: [DEC-190]
related: [DEC-065, DEC-076, DEC-150, DEC-176, DEC-170, DEC-177, DIS-049, DIS-052, EXP-005]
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
| Gallbladder | same labeling project | 1 | 0.891 | 0.838 (0.803 to 0.883) |
| Liver | two labeling projects | 98 | 0.911 (0.904 to 0.918) | as above |
| Kidney | two labeling projects | 98 | 0.912 (0.904 to 0.920) | as above |

*Table 1. Dice between two outlines of the same image in dataset 261023 (percentile bootstrap over
pairs, 2,000 replicates), beside the R4 test Dice of EXP-005 (cluster bootstrap over datasource
groups). The two columns are on different images: a reference line, not a paired test. Pairs where
only one labeling has the organ are left out (liver 5, kidney 4, stomach 2 in the first set); the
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

## Addendum of 2026-12-10: the audience, and how others state such claims

The user answered open question 1: the audience is **both buyers** (hospitals, clinics) **and
partners** (ultrasound device makers, software integrators). The user then asked for examples of
performance claims of anatomy labeling models, in papers and on product pages, "to see what we can
do". Three more agents looked; their sources [9] to [18] were read through a fetch tool that
summarises pages, and the FDA rows through a site that mirrors the FDA summary text.

**F13. What product pages claim.** Of 9 buyer-facing claims from 5 companies, 4 are time or
keystrokes saved (GE: "65% faster measurements and 80% fewer system interactions", an internal
study with no n [9]; Philips: measurement time down "by up to 55%", 5 subjects and 7 experts, on
saved images [10]), 4 are coverage (Siemens: recognises and labels "17 anatomical views" and makes
"12 key measurements in milliseconds", no method [11]) and 1 is accuracy against experts (Philips:
"average accuracy of over 93% when compared to manual measurements by clinical experts", 150
subjects, 3 experts [10]). No page gives a Dice, a frame rate, a model size, or an accuracy per organ
for liver, kidney, gallbladder or stomach.

**F14. What clearance summaries show.** They carry the method the pages leave out: a test set
apart from training data, 2 or 3 expert readers as the reference, and an acceptance level set in
advance. Philips kidney length (K253595): limits of agreement -7.10% to 8.02% against a criterion of
plus or minus 14.3%, 150 exams at 3 sites, 3 sonographers averaged [12]. Anatomy highlighting for
nerve blocks (K232787): correct in 96.7% of 183 scans, false positive 1.1%, false negative 2.2%,
against levels of at least 80%, under 5% and under 15% [13]. Test sets are small: 30 to 150
subjects.

**F15. What papers claim.** Of 21 papers on ultrasound anatomy labeling, 8 lead with speed, about
8 with "outperforms other models", 6 with a comparison against clinicians, and 3 report a number on
an external or unseen test. Runtime where stated: 16 to 120 ms per image; one runs at 26 ms per
frame on a tablet [14]. A published anatomy labeling device identified the structure in 93.5% of
1,624 cases with 3.5% false positives and 3.0% false negatives [15]. No paper was found that tests
one model on liver, kidney, gallbladder and stomach with a result per organ on hospitals not seen in
training; the nearest are a challenge report (kidney Dice 0.906 on a test set with one unseen
centre [16]) and a single-hospital model for several abdominal structures [17]. A spleen injury
model was compared with three physicians on an external set (Dice 0.74 against 0.76 to 0.79) [18].

**F16. What we hold for a partner's questions.** Recipe R4's encoder has 87.6 million parameters
and 350 MB of weights; one training run took 1.65 hours on one A100 GPU (about 3.6 US dollars,
estimated; EXP-005). No inference time, frame rate or memory figure is recorded, and the code has no
export to a deployment format. The licence terms of the DINOv3 encoder weights were not checked for
commercial use; a user decision of 2026-11-18 set licences aside for research. The market strategy
study (version 2, 2026-12-02) says dataset 261023 "holds no record of consent or licence". Licences
of the public sets copied in the train split are recorded in their records under
`docs/datasets/public/`; they do not block use (the user, 2026-12-10).

**What we can do: claim forms that others use, and what each needs from us.**

| Claim form (who uses it) | Our version | Have now | Still needed |
|---|---|---|---|
| "Within expert variability" (clearance summaries [12], the spleen paper [18]) | Model against labeler beside labeler against labeler, per organ | Liver 0.907 against 0.895, kidney 0.910 against 0.889 (fact F6), different images, 13 to 36 pairs | A planned read by 3 readers on the same test images |
| "Accuracy of N% against experts, n images, k readers" (Philips [10]) | Dice at least 0.80 for liver, kidney, gallbladder on 2,168 images of 11 datasource groups not in training | Yes (EXP-005) | What the 11 groups are |
| "Correct identification N%, false positive N%" with levels set in advance ([13], [15], K253366 of fact F8) | Organ detection sensitivity and false positive rate per organ | False positive rate from W2: kidney 4.9%, gallbladder 5.9%, stomach 28.6%, liver 41.6% | Sensitivity (value table task); the liver-negative re-read |
| "Length within plus or minus X% of experts" ([12]) | Long axis of the kidney outline, model against labeler, limits of agreement in percent | No | Inference on the test split through the new entry point |
| "N% faster, N% fewer clicks" (GE [9], Philips [10]) | Share of model outlines accepted unchanged, and time per outline against drawing by hand | No | The accept-or-edit study with time |
| "Runs in N ms on device X" (papers; partners) | ms per image on CPU and GPU, model size, an exported model | No | A runtime measurement on synthetic input |
| "N organs or views" (Siemens [11]) | One model, four organs | Yes | - |
| "Tested on unseen sites, per organ" (3 of 21 papers; asked for by the FDA draft guidance, fact F8) | Per-organ result with interval on 11 unseen datasource groups | Yes | What the 11 groups are |

*Table 2. Claim forms found in product pages, clearance summaries and papers, beside what epic 1
can state today. The rarest evidence in the field (one model, several organs, per-organ results on
unseen sources) is the one we already have; the commonest buyer claim (time saved) is the one we
have nothing for.*

The liver false positive rate (41.6% of liver-absent test samples) is far from the levels others
state (under 5%). It decides whether an "organ recognition" claim can be made at all, so the
liver-negative audit and re-read ([DIS-049](DIS-049-epic1-low-test-w2-liver-label-check.md), low test W2 liver) come before any such claim.

**F17. Organ detection and paired differences from the existing records (2026-12-10).** Computed
from the per-sample records of EXP-005 with throw-away code, after reproducing its test W1 and W2 to
three decimals; 95% confidence intervals by cluster bootstrap over the 11 test datasource groups.

| Organ | Sensitivity, R4 (n organ present) | False positive rate, R4 (n organ absent) | Share of outlines with Dice at least 0.80 | R4 minus R1, Dice (paired) |
|---|---|---|---|---|
| Liver | 0.998 (0.991 to 1.000), 1,617 | 0.416 (0.323 to 0.565), 543 | 0.929 | +0.016 (+0.009 to +0.022) |
| Kidney | 0.991 (0.959 to 0.998), 1,063 | 0.049 (0.000 to 0.391), 718 | 0.946 | +0.031 (+0.018 to +0.044) |
| Gallbladder | 0.981 (0.953 to 1.000), 268 | 0.059 (0.029 to 0.074), 1,495 | 0.825 | +0.104 (+0.045 to +0.133) |
| Stomach | 0.886 (0.671 to 0.977), 367 | 0.286 (0.079 to 0.514), 1,512 | 0.379 | +0.013 (-0.051 to +0.058) |

*Table 3. Organ detection on the test split for R4 (sensitivity: organ present and at least one
pixel predicted; false positive rate: organ known absent and at least one pixel predicted), the
share of organ-present samples with Dice at least 0.80, and the paired Dice difference between R4
and R1 (TransUNet). With 11 clusters the intervals are rough.*

Of the 543 liver-absent test samples, 542 are kidney views (kidney present). The predicted liver
area is under 1% of the crop in 70.3% of them and under 5% in 86.6%. On the val split, which shares
datasource groups with train, the liver false positive rate of R4 is 0.071 (630 samples). Without
the three near-linked test groups the table changes by at most 0.006 for liver, kidney and
gallbladder. The kept version of this analysis is the value table task of DEC-190.

## Open questions

1. Answered on 2026-12-10: buyers and partners (see the addendum).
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
9. **[9]** GE HealthCare press release on the LOGIQ systems.
   https://www.gehealthcare.com/en/about/newsroom/press-releases/ge-healthcare-introduces-next-level-logiq-ultrasound-systems-driving-improved-everyday-performance-and-smarter-clinical-insights
10. **[10]** Philips, Auto Measure Abdomen product page.
   https://www.philips.co.uk/healthcare/technology/auto-measure-abdomen-ultrasound-ai
11. **[11]** Siemens Healthineers, ultrasound artificial intelligence page.
   https://www.siemens-healthineers.com/ultrasound/ultrasound-artificial-intelligence
12. **[12]** FDA 510(k) K253595 (Philips, automatic abdominal measurement), read on a mirror of the
   summary: https://fda.innolitics.com/device/K253595
13. **[13]** FDA 510(k) K232787 (anatomy highlighting for nerve blocks), read on a mirror of the
   summary: https://fda.innolitics.com/device/K232787
14. **[14]** Landmark localisation for the FAST examination, PLoS One 2026.
   doi:10.1371/journal.pone.0360536 (abstract only).
15. **[15]** Bowness et al., Br J Anaesth 2023;130:217. doi:10.1016/j.bja.2022.06.031 (abstract
   only).
16. **[16]** Report of the UUSIC25 challenge. https://arxiv.org/abs/2512.17279
17. **[17]** Chang et al., Front Artif Intell 2025. doi:10.3389/frai.2025.1618607
18. **[18]** Splenic trauma segmentation, BMC Med Imaging 2026. doi:10.1186/s12880-026-02659-8
   (abstract only).
