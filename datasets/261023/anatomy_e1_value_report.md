# Upper-abdomen anatomy model: value report

**Draft of 2026-12-10**, written by a research assistant session (`/assist`, scope: epic 1, member
dev02) on the team lead's request. Epic 1 is the upper-abdomen anatomy segmentation epic (mission
[DEC-065](../../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md)). The report
follows [DEC-190](../../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md)
(epic 1 value case): every number stands beside a reference line that a buyer or partner can judge,
and weak results are shown with the same weight as strong ones (its rule 7). All numbers come from
the records in the section "Sources"; nothing here is new analysis.

## In one minute

The model outlines the liver, kidney, gallbladder and stomach on an upper-abdomen ultrasound image.
The numbers below are for the primary model (recipe R4, DINOv3 ConvNeXt-B encoder) on the test
split: 2,168 images from 11 datasource groups that the model never saw in training.

| What a reader wants to know | Liver | Kidney | Gallbladder | Reference line |
|---|---|---|---|---|
| How well does the outline match our labeler's? (mean Dice, 1 = identical) | 0.907 | 0.910 | 0.838 | Our labeling team outlining the same image twice: liver 0.895 to 0.911, kidney 0.889 to 0.912 |
| How often is the outline good? (share of images with Dice 0.80 or more) | 92.9% | 94.6% | 82.5% | 0.80 is the level a cleared product used for Dice |
| Does it find the organ when it is there? | 99.8% | 99.1% | 98.1% | A cleared product used "miss rate under 15%" |
| Is it better than a standard model? (Dice gain over TransUNet, same images) | +0.016 | +0.031 | +0.104 | Zero = no gain |

*Table 1. The four headline results of recipe R4 on the test split (liver n = 1,617 images, kidney
n = 1,063, gallbladder n = 268). 95% confidence intervals are in Tables 3, 5 and 7. Sources:
value table record and EXP-009 (section "Sources").*

Three more points a reader should have before the detail:

- **Against an outside human.** On public liver images with outlines by the publishing team (AUL),
  the model agrees with those outside annotators (Dice 0.923) at least as well as our own labeler
  does (0.914). These images are from the val split, so this is a first number, not a test result;
  the test is planned (section 4).
- **The yardstick is sound.** Our labeler agrees with AUL's annotators at Dice 0.904 on 726 images,
  the same range as our team's own repeat outlines (section 2).
- **The weak points.** The stomach outline is not good enough to claim (Dice 0.618). The model
  draws abdominal organs on images that are not of the abdomen. It draws a small liver on 41.6% of
  the kidney views that our labels call "liver absent"; whether that liver is really there is not
  known yet (sections 6 and 8).

## 1. What was tested, and how

- **Model.** One network gives one outline per organ for four organs. The report describes recipe
  R4, the best of the six recipes of [EXP-005](../../experiments/EXP-005-epic1-six-recipes-seed0.md)
  (six epic 1 recipes, one training run each). The baseline is recipe R1 (TransUNet).
- **Data.** Project dataset 261023: 14,836 training samples, 3,007 val samples (used to choose the
  checkpoint) and 2,168 test samples. The test split holds 11 datasource groups (a datasource group
  is a set of image sources that belong together, for example one hospital's export); none of them
  is in training or val.
- **Reference.** Each test image has outlines drawn by our labeling team. Dice is the overlap
  between the model's outline and that outline: 1 means identical, 0 means no overlap.
- **Intervals.** A 95% confidence interval is given for every number. On the test split it is
  computed over datasource groups, so it reflects how much results differ between sources.

## 2. How good is the yardstick: the quality of our labels

Every score in this report measures agreement with our labeling team. So the first question is how
consistent that team is. Two measurements exist without additional labeling.

| Comparison | Liver | Kidney | Stomach |
|---|---|---|---|
| The same image outlined twice inside one labeling project | 0.895 (0.876 to 0.912), n = 36 | 0.889 (0.853 to 0.919), n = 13 | 0.694 (0.614 to 0.765), n = 6 |
| The same image outlined in two labeling projects | 0.911 (0.904 to 0.918), n = 98 | 0.912 (0.903 to 0.920), n = 98 | no pairs |
| Our labeler against the outside annotators of AUL | 0.904 (0.898 to 0.909), n = 726 | not outlined by AUL | not outlined by AUL |

*Table 2. Agreement between two human outlines of the same image (outline Dice, mean with 95%
confidence interval, n = image pairs). AUL is a public liver set whose 735 images are also in
dataset 261023; its publishing team drew its own liver outlines. All AUL images come from one
datasource, so that interval is too narrow. Source: human lines record.*

What this shows:

- **Two humans agree at about 0.90 Dice on liver and kidney.** That is the ceiling a model can be
  expected to reach against one human's outline.
- **Our labeler matches an outside team.** The agreement with AUL's annotators (0.904) is the same
  for normal livers (0.900, n = 100), benign masses (0.905, n = 200) and malignant masses (0.904,
  n = 426). The team lead states that every labeling was done independently, without reference to
  earlier or public outlines (statement of 2026-12-10).
- **Stomach outlines are hard for humans too.** Two human outlines of a stomach agree at 0.694
  (6 pairs only). The model's stomach score (0.618) is limited by the labels as well as the model.

Limits: the repeat outlines were not planned as a study; who drew each one is not recorded; the
gallbladder has one repeat pair only, so it has no human line yet.

## 3. Outline quality on unseen sources

| Organ | Mean Dice (95% confidence interval) | n | Share with Dice 0.80 or more | Human line (Table 2) |
|---|---|---|---|---|
| Liver | 0.907 (0.877 to 0.928) | 1,617 | 92.9% | 0.895 to 0.911 |
| Kidney | 0.910 (0.873 to 0.923) | 1,063 | 94.6% | 0.889 to 0.912 |
| Gallbladder | 0.838 (0.803 to 0.883) | 268 | 82.5% | none yet |
| Stomach | 0.618 (0.391 to 0.750) | 367 | not claimed | 0.694 (6 pairs) |

*Table 3. Recipe R4 against our labeling team's outlines on the test split (11 datasource groups not
seen in training). Source: value table record, EXP-009.*

- **Liver and kidney: the model agrees with our labeler as closely as two human outlines agree with
  each other.** The comparison is of ranges, not of the same images: the human pairs come from
  other images than the test split.
- **The result does not depend on look-alike images.** 3 of the 11 test groups hold images that
  resemble training images. Without those 3 groups (1,669 images left) the scores are 0.908 (liver),
  0.916 (kidney) and 0.831 (gallbladder).
- **The boundary is close.** 87.5% of the kidney boundary, 82.7% of the liver boundary and 88.9% of
  the gallbladder boundary lie within 5 pixels of the labeler's (on the model's 224 by 224 input).
- **Against the level of a cleared product.** A cleared abdominal product (510(k) summary K253366)
  used Dice 0.80 as its acceptance level. Liver, kidney and gallbladder are above 0.80 with the
  whole 95% confidence interval. That product was tested on other images, so this is context, not a
  head-to-head result.

## 4. Against an outside human: the AUL liver images

AUL's images carry two human liver outlines: ours and the publishing team's. That allows a
three-way comparison on the same images.

| AUL images | n | Model against our labeler | Model against AUL's annotators | Our labeler against AUL's annotators |
|---|---|---|---|---|
| In the val split | 101 | 0.935 (0.924 to 0.944) | 0.923 (0.912 to 0.934) | 0.914 (0.900 to 0.926) |
| Left out of the sample file (never used) | 61 | 0.893 (0.856 to 0.918) | 0.903 (0.885 to 0.919) | 0.874 (0.853 to 0.893) |

*Table 4. Mean liver Dice between three outlines of the same AUL images: the model (recipe R4), our
labeler, and AUL's annotators, with 95% confidence intervals over images. The val split is the
split used to choose the checkpoint, and it shares a datasource with 567 training images: these
rows are not a test result. All images are one datasource, so the intervals are too narrow. Source:
AUL three-way record.*

- **The model is as close to the outside annotators as our own labeler is.** On the val images the
  model is 0.010 Dice closer (95% confidence interval +0.003 to +0.017, same images). The baseline
  R1 shows no such gain (-0.001).
- **The 61 images never used for training or checkpoint choice point the same way** (0.903 against
  0.874). They were left out for image quality, so they are harder images, and there are few.
- **Why this is not yet a test.** 567 other images of the same datasource were in training, and AUL
  gives no patient key, so a patient may be on both sides. The numbers are likely higher than on a
  new datasource; by how much is not known.
- **Planned test.** [DEC-193](../../decisions/DEC-193-epic1-public-hold-out-aul-group-to-test-sample-file-v4-retrain.md)
  (epic 1 public hold-out, proposed) trains the model again without any AUL image and then scores
  all 726 images once, against a level fixed in advance.

## 5. Finding organs, and measuring the kidney

| Measure | Liver | Kidney | Gallbladder |
|---|---|---|---|
| Organ present and found (sensitivity) | 99.8% (99.1 to 100), n = 1,617 | 99.1% (95.9 to 99.8), n = 1,063 | 98.1% (95.3 to 100), n = 268 |
| Length within 14.3% of the labeler's | not a clinical measure | 89.3% (84.1 to 92.5), n = 1,053 | not a clinical measure |

*Table 5. Organ detection and kidney length for recipe R4 on the test split, with 95% confidence
intervals. Length is the longest axis of the outline; 14.3% is the acceptance band of a cleared
kidney measurement product (510(k) summary K253595, read on a mirror site). Source: EXP-009.*

- **The model almost never misses an organ that is there.** The miss rates (0.2%, 0.9%, 1.9%) are
  far below the 15% level a cleared anatomy-highlighting product used (510(k) summary K232787, read
  on a mirror site).
- **Kidney length: 9 in 10 within the band, median difference 4.6%.** The stricter form of that
  product's criterion is not met: the 95% limits of agreement are -21.8% to +16.1%, wider than
  plus or minus 14.3%. About 1 kidney in 10 is outlined shorter than the labeler's. The settings
  differ (our reference is one labeler's outline on any kidney image; theirs was the mean of three
  sonographers on kidney exams), so the level is context, and the honest sentence is "not shown yet".

## 6. Where the model draws more than the labeler

On 226 of the 543 test images that our labels call "liver absent" (41.6%), the model draws a
liver. 542 of these 543 images are kidney views, where a liver is often in the picture. The team
lead's reading is that the labeler left out livers that take a small part of the image, so the
model may be right where the label is not.

What the records show:

- **"Liver absent" means "no liver outline was drawn".** Every one of the 33,526 organ-absent states
  in the sample file comes from a finished labeling task without an outline of that organ. None
  comes from an explicit "absent" answer. The labels cannot tell an absent liver from one that was
  not drawn.
- **Most of these livers are small.** The share falls from 41.6% (any pixel) to 29.7% (at least 1%
  of the image) and 13.4% (at least 5% of the image). On the val split the three shares are 7.1%,
  5.4% and 1.3%.
- **Whether the liver is really there is not known yet.** A blinded read settles it: a person looks
  at 100 of these images without seeing the model's output and says whether a liver is visible.
  The notebook for this read is ready (`notebooks/data/e1-liver-absent-blinded-read.ipynb`).

Until the read is done, the supported sentence is an observation: "the model draws a liver, mostly
a small one, on 4 in 10 kidney views that carry no liver outline". "The model sees livers the
labeler left out" is a hypothesis.

## 7. Better than a standard model

| Gain of R4 over R1, same test images | Liver | Kidney | Gallbladder |
|---|---|---|---|
| Dice | +0.016 (+0.009 to +0.022) | +0.031 (+0.018 to +0.044) | +0.104 (+0.045 to +0.133) |
| Boundary within 2 pixels | +0.069 (+0.057 to +0.079) | +0.102 (+0.084 to +0.109) | +0.181 (+0.088 to +0.227) |
| Share of lengths within 14.3% | +0.059 (+0.040 to +0.093) | +0.061 (+0.034 to +0.092) | +0.154 (+0.126 to +0.234) |

*Table 6. Recipe R4 minus recipe R1 (TransUNet, a widely used medical segmentation model) on the same
test images, paired, with 95% confidence intervals. Every interval is above zero. Source: EXP-009.*

The gain is largest where it is hardest: the gallbladder, the smallest organ. For finding organs
the two models do not differ.

## 8. Weak points and limits

| Weak point | Number | What it means for use |
|---|---|---|
| Stomach outline | Dice 0.618 (0.391 to 0.750), n = 367 | No stomach claim; the labels themselves are inconsistent (Table 2) |
| Images that are not of the abdomen | Liver drawn on 73.6% of 500 breast images and 96.1% of 77 thyroid images; kidney on 84.8% of the breast images | For upper-abdomen images only. The model was never shown other body parts and has not learned to draw nothing |
| Organs drawn where the label says absent | Liver 41.6% (n = 543), stomach 28.6% (n = 1,512), gallbladder 5.9% (n = 1,495), kidney 4.9% (n = 718) | Liver: see section 6. Kidney: the interval is 0% to 39.1%, so no kidney claim |
| Kidney length, strict criterion | Limits of agreement -21.8% to +16.1% | "Within 14.3%" is not shown (section 5) |
| One training run | One seed per recipe | Differences between recipes smaller than the intervals are not established |
| One labeling team as reference | All test scores | "As good as a human reader" is not claimed; section 4 is the first step |
| Public images in training | 14.2% of training samples are exact copies of public images | "Trained on private data only" cannot be said |

*Table 7. Weak points of recipe R4, with their numbers. Test split unless stated; breast and thyroid
images are from dataset 261023 and were not in training. Sources: value table record, false
positive record, EXP-009.*

## 9. Size and speed

Recipe R4 has 91.4 million parameters and its weights take 366 MB. On a shared 2-core virtual
machine without a graphics card it needs 398 ms per image (median, one image at a time), about 2.5
images per second. These are upper bounds for that machine, measured with random weights on random
input; a device figure needs a run on the device. Source: [TASK-464](../../../backlog/tasks/task-464%20-%20Epic-1-model-runtime-and-size-on-synthetic-input-parameter-count-weight-size-time-per-image-on-CPU-and-GPU-at-the-recipes-input-size-and-an-export-check-for-the-partner-claims-of-DEC-190.md) (epic 1 model runtime and size),
script `scripts/bench_model_runtime.py`.

## 10. What comes next

| Step | What it adds | Needs |
|---|---|---|
| Blinded read of 100 "liver absent" images | A false positive rate that does not rest on missing outlines; the test of section 6 | About 30 minutes of the team lead |
| Retraining without AUL (DEC-193, epic 1 public hold-out, proposed) | A real test against outside annotators on 726 public liver images | The team lead's yes; about $7.5 of computing |
| Open Kidney (public kidney set with two sonographers per image) | The same three-way comparison for the kidney | A registration by the team lead |
| Non-abdominal images as "draw nothing" training samples | Removes the largest weak point of Table 7 | A training decision |

*Table 8. Next steps and what each adds to the value case.*

## Example images

Images are patient data and are not part of this report. The notebook
`notebooks/data/e1-value-report-gallery.ipynb` shows example images with the outlines of the model,
our labeler and AUL's annotators on machine01. It picks the examples by a fixed rule (the cases at
the 10th, 50th and 90th percentile of Dice, and random ones), not by hand.

## Sources

| Record | What it holds | Code that computes it |
|---|---|---|
| [Value table record](anatomy_e1_value_table.md) | Test split scores per organ and per datasource group, detection rates, R4 against R1 | `notebooks/data/e1-value-table.ipynb` |
| [Human lines record](anatomy_e1_human_lines.md) | Repeat-labeling agreement, our labeler against AUL's annotators | `notebooks/data/e1-outline-human-lines.ipynb` |
| [EXP-009](../../experiments/EXP-009-epic1-test-split-axis-boundary-detection.md) | Kidney length, boundary agreement, detection rates beside levels fixed in advance | `scripts/eval_public.py`, `notebooks/data/e1-test-split-levels.ipynb` |
| [AUL three-way record](anatomy_e1_aul_val_three_way.md) | The model against two human outlines on AUL images | `notebooks/data/e1-aul-val-three-way.ipynb` |
| [False positive record](anatomy_e1_false_positive_rate.md) | How the organ-absent states arose, non-abdominal images, minimum-area rules | `notebooks/data/e1-false-positive-rate.ipynb` |
| [EXP-005](../../experiments/EXP-005-epic1-six-recipes-seed0.md) | The six training runs | training configs under `configs/train/` |

*Table 9. The records behind this report and the code in the repository that computes their
numbers.*

Not verified in this report: the three 510(k) summaries were read by research agents (K253366 at
the FDA site, K253595 and K232787 on a mirror site) and should be read again at the source before
any outside use.
