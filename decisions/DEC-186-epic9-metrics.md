---
id: DEC-186
title: Epic 9 metrics - malignancy score pooled over the predicted lesion, final bar AUC at least 0.85 with a three-way verdict per test, claim 1 judged on the two biopsy-referenced tests, a separate operating-point condition at the 0.95 sensitivity threshold, intervals over patients, outline level mean Dice 0.75
status: proposed
area: [training, datasets]
created: 2026-12-09
from: [DIS-107]
related: [DEC-168, DEC-171, DEC-172, DEC-173, DEC-175, DEC-176, DEC-112, DEC-114, DEC-184, DIS-094, DIS-101]
superseded_by:
---
# DEC-186: Epic 9 metrics

**Status: proposed.** Drafted by a research assistant session (`/assist`, theory mode) on 2026-12-09
for
[TASK-406](../../backlog/tasks/task-406%20-%20Decide-epic-9-metrics-malignancy-score-and-final-bar-the-high-sensitivity-operating-point-intervals-over-patients-and-sources-outline-score-results-per-reference-type-DEC-168.md)
(decide: epic 9 metrics), and changed on the same day after an independent second opinion (section
"Second opinion" of DIS-107, named below). It is accepted only when the user says so.

## Context

Rule 7 of [DEC-168](DEC-168-epic9-mission-breast-lesion-diagnosis.md) (epic 9 mission, breast
ultrasound diagnosis) set a provisional bar and left the final one to the metrics topic. Rule 2 of
[DEC-171](DEC-171-epic9-model-task-definition-disease-scope.md) (epic 9 task definition) fixed the
form of the malignancy score and left its formula here; its rule 7 needs an outline level for the
fallback. The facts are K1 to K9, K12 and K15 of
[DIS-107](../discussions/DIS-107-epic9-metrics-model-optimisation-proposals.md) (epic 9 proposals:
metrics, model, optimisation): seven datasource groups can be a test split; two tests have a biopsy
reference and two more the pathology field of a public set, whose tag is of low to medium
confidence; readers alone reach an AUC (area under the receiver operating characteristic curve) of
0.83 in the literature and 0.889 on BUS-BRA; published models reach 0.719 on average on a set not
seen in training; in epic 3 (spot liver diseases) a threshold fitted on validation did not hold on
test.

Datasource group letters are those of Table 1 of DIS-107: H is the public set BUS-BRA, I the public
set BUSI_WHU, J and F hold datasources of the public set BUS-CoT, S is the sealed public set BrEaST.

## Decision

1. **The malignancy score of an image.** The predicted lesion is the set of pixels whose most
   probable class is benign lesion or malignant lesion. The score is the sum of the malignant
   probability over the predicted lesion, divided by the sum of the benign plus the malignant
   probability over it. When the predicted lesion is empty, the same ratio is taken over all pixels
   of the image and the image is marked "no lesion predicted". The formula is fixed here and is not
   chosen on validation. Stored per image next to it: the ratio over all pixels, the share of the
   image in the predicted lesion, the mark, and the Dice against the reference outline.
2. **The final bar of the malignancy score, with a three-way verdict per test.** On a test split:
   - **met**: AUC at least 0.85, and the lower end of its 95% confidence interval at least 0.80;
   - **missed**: the upper end of the 95% confidence interval is below 0.85;
   - **not settled**: every other case.

   It applies to every held-out datasource group that meets the test minimum (rule 8 of
   [DEC-175](DEC-175-epic9-dataset-preparation-splitting.md), epic 9 dataset preparation and
   splitting) and to the sealed set, as rule 5 of
   [DEC-173](DEC-173-epic9-reference-standard-reader-ambiguity.md) (epic 9 reference standard and
   reader ambiguity) and rule 9 of
   [DEC-172](DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md) (epic 9
   answers to the seven research questions) ask; "met" is the criterion of that rule 9. No run and
   no seed is added to change a verdict.
3. **The verdict on claim 1 of the mission** (the score separates biopsy-referenced benign from
   malignant lesions on datasource groups not seen in training). Claim 1 is judged on the two tests
   with a biopsy reference: the held-out group H (BUS-BRA) and the sealed set S (BrEaST). It is met
   when both are "met", missed when either is "missed", and not settled otherwise. Reported against
   the same rule, each with its reference type tag, and no part of the verdict:
   - F and J (pathology field of the public set BUS-CoT, as a second line "tissue reference as the
     public set states it"), with the mark that another datasource of the same public set is in
     training when one of them is held out;
   - B, D, E and I (reference not stated); I carries the mark that it is the validation group of
     the other folds.
4. **Seeds of the verdict.** Each test of the verdict is scored with seeds 0, 1 and 2 of the final
   recipe; the verdict uses the median AUC over the three, and each seed's value is reported. The
   number of seeds is not changed after a test result was read.
5. **The operating point.** The threshold is the highest score threshold at which the sensitivity
   on the validation split is at least 0.95. Reported on each test split at this threshold:
   sensitivity and specificity, each with its 95% confidence interval. Reported next to it: the
   same pair at the threshold fitted on validation for the human reader's sensitivity (93.2% on
   BUS-BRA; rule 10 of DEC-172, the epic 9 research answers), and, marked "fitted on test, for
   diagnosis only", the specificity at a test sensitivity of 0.95.
6. **The operating-point condition, a result of its own and no part of claim 1.** At the threshold
   of rule 5, the test sensitivity on H is at least 0.90. On S the same number is reported with its
   interval and not judged (98 malignant images: about plus or minus 0.05). The specificity has no
   bar; it stands next to the human reader's line (77.6% at 93.2% sensitivity on BUS-BRA). A miss
   opens threshold and calibration work on validation, not the fallback of DEC-171 rule 7. This is
   an addition to rule 7 of DEC-168 (the epic 9 mission), which only reports the operating point.
7. **The three score zones** (rule 9 of DEC-173, the epic 9 reference standard decision). Lower
   threshold: the highest one with a validation sensitivity of at least 0.98. Upper threshold: the
   lowest one with a validation specificity of at least 0.95. Reported per test split with no bar:
   the share of images and the share of malignant images in each zone, with 95% confidence
   intervals and the share of malignant images of the whole test split next to them. The lower
   zone is no claim about the limit of 2% malignant lesions of BI-RADS category 3, which depends on
   how many lesions are malignant in the set.
8. **Group G** (the copy of UDIAT in 261023; 48 malignant images, below the test minimum) is left
   out of training in the run that holds out group D and is scored by that run. Its malignancy line
   is reported with its interval and no verdict; its outline line stands next to published results
   on UDIAT. **This departs from rule 8 of DEC-175** (epic 9 dataset preparation and splitting: a
   group below the minimum only trains) for this one group in this one fold, at the cost of 153
   training images. There are 7 leave-one-datasource-group-out folds, not the "up to 8" of the
   consequences of DEC-175.
9. **95% confidence intervals.** Percentile bootstrap, 2,000 replicates, seed 0, as in rule 7 of
   [DEC-112](DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md) (epic 3 metrics),
   but the resampled unit is inside the group: the patient or case, where the sample table gives an
   identifier for every image of the group; the duplicate group of the sample table, where it gives
   none; the image otherwise. Every result line names its unit, and a line resampled over images
   says that its interval is too narrow. Across the held-out groups the report gives the mean and
   the range of the AUC, and no interval.
10. **The outline score** is Dice per image, on images that have a reference outline; an image
    marked "no lesion predicted" has a Dice of 0. Reported per test split and per source class
    (benign, malignant): mean, median, and the share of images below 0.5, next to the shares of
    the labeler-against-mask comparison on 261023 (5.6% benign, 20.3% malignant; fact K6 of
    DIS-107).
11. **The outline level:** a mean Dice of at least 0.75 on a held-out public group scored against
    the set's own masks. It is the level that rule 7 of DEC-171 (epic 9 task definition) names for
    the fallback, judged on H. Claim 2 of the mission (the outline agrees with human-drawn
    outlines) is met when H, J and S reach it. The validation group I, the part of group F that has
    public masks and group G are reported against it and are no part of claim 2. An outline result
    against the labeler's outline of 261023 is reported with the limit that DEC-172 (the epic 9
    research answers) states and counts toward no level.
12. **Reported apart, with no bar:**
    - the abscess line the user agreed on 2026-12-09: per held-out datasource group, the share of
      images with any predicted abscess pixel;
    - lesion against normal, where a test split has at least 50 normal images: the AUC of the
      share of the image in the predicted lesion;
    - the check line of rule 10 of DEC-173 (the left-out samples that have a source class): an AUC
      when it has at least 50 benign and 50 malignant images, counts otherwise;
    - the cuts by the human reader's category (rule 7 of DEC-173) on H and S;
    - on S, the lines for the biopsy reference and for the follow-up reference apart (rule 5 of
      DEC-173);
    - images with more than one reference outline apart (rule 6 of DEC-171);
    - where a public set gives the lesion type, the AUC with the lesions it calls a cyst removed
      (the question in the consequences of DEC-171);
    - per test split and class, the count of lesion images marked "no lesion predicted", the AUC
      with these images set to a score of 0, and the AUC on the images whose predicted lesion
      overlaps the reference outline;
    - the AUC of the share of the image in the predicted lesion alone, and the rank correlation of
      the score with it: a check that the score is more than lesion size.
13. **Checkpoint selection.** One checkpoint per run serves both outputs, because the score is
    pooled over the predicted lesion: among the epochs whose validation mean Dice is within 0.02 of
    the run's best, the one with the highest validation AUC. The result of the last epoch is
    reported next to it. The two checkpoint groups of
    [DEC-114](DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md) (checkpoint
    selection in two groups) are not used in epic 9.
14. **Test looks.** A recipe is changed on validation results only. The report lists every scoring
    of a test split (run, date, recipe). A change of recipe made after a test result of the same
    fold was read is named in the report.
15. **The sealed test.** BrEaST is scored in one scoring event (rule 1 of
    [DEC-176](DEC-176-epic9-benchmark.md), epic 9 benchmark), by the final models: the frozen
    recipe trained on every used datasource group except the validation group BUSI_WHU, seeds 0, 1
    and 2, with the thresholds of rules 5 and 7 fitted on BUSI_WHU. The report says that H is
    scored by models that did not train on H, and S by models that did.

## Consequences

- **How often a good model fails claim 1 by chance.** A formula estimate by this session (normal
  approximation of the AUC variance, per image, the two tests taken as independent, one seed):

  | True AUC on H and on S | Chance that claim 1 comes out "met" | Chance that S comes out "missed" |
  |---|---|---|
  | 0.85 | about 0.25 | about 0.03 |
  | 0.87 | about 0.77 | below 0.01 |
  | 0.89 | about 0.96 | below 0.01 |

  Table: chance of each verdict of rules 2 and 3 for a model of a given true AUC. The sealed set S,
  with 98 malignant images, carries nearly all of the chance of "not settled". A model that is just
  at the bar is "met" in one case of four.
- The bar is above most published results on sets not seen in training (mean AUC 0.719, fact K7 of
  DIS-107, the epic 9 proposals on metrics, model and optimisation). A miss is possible; the
  planned answer is the fallback of DEC-171 rule 7, a classifier on the lesion crop.
- The numbers 0.90 (rule 6), 0.75 (rule 11) and 0.02 (rule 13) are this session's judgement, with
  no published level behind them (open question 4 of DIS-107). The 0.85 and the 0.95 come from rule
  7 of DEC-168, the 0.80 from rule 9 of DEC-172, the 50 from rule 8 of DEC-175.
- Every threshold is fitted on BUSI_WHU, whose reference type is "not stated"; rule 6 measures what
  that costs on test.
- The fold that tests BUSI_WHU trains on the same images as fold 1 and differs only in the group
  that selects the checkpoint.
- New code: the pooled score with its per-image record; an epic 9 report with intervals over
  patients (the epic 3 and epic 7 reports resample datasource groups and demand their own classes);
  a fold with no test group for the final models, and a fold that leaves group G out, which the
  fold maker cannot express today.
- The case mix of the reported groups differs: the datasource inside J is a teaching library, and
  the cyst share is known only where a public set gives lesion types. The lines of rule 12 show the
  effect; they do not remove it.
