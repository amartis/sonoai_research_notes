# Upper-abdomen anatomy model: value report

**Draft of 2026-12-10**, prepared on the team lead's request. It reports on epic 1, the
upper-abdomen anatomy segmentation epic (mission
[DEC-065](../../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md)), and follows
[DEC-190](../../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md)
(epic 1 value case): every number stands beside a reference line (a number from other readers or
products that a buyer or partner already trusts), and weak results are shown with the same weight
as strong ones (rule 7 of that decision). All numbers come from the records in the section
"Sources"; nothing here is new analysis.

## In one minute

The model outlines the liver, kidney, gallbladder and stomach on an upper-abdomen ultrasound image.

Words used below:

- **Dice** measures how well two outlines of the same organ overlap: 1 means identical, 0 means no
  overlap.
- **Model R4** is the primary model of the project (one of six training setups, called recipes; its
  image encoder is DINOv3 ConvNeXt-B).
- **Test split:** 2,168 images held back from training. They come from 11 datasource groups that
  gave no image to training. A datasource is one origin of images, for example one hospital's
  export or one public collection; datasources that share an image are joined into a datasource
  group, and a group is never divided between training and test.

| What a reader wants to know | Liver | Kidney | Gallbladder | Stomach | Reference line |
|---|---|---|---|---|---|
| How well does the outline match our labelers' outline? (mean Dice) | 0.907 | 0.910 | 0.838 | 0.618, weak | Two human outlines of the same image: liver 0.895 to 0.911, kidney 0.889 to 0.912, stomach 0.694 |
| How often is the outline good? (share of images with Dice 0.80 or more) | 92.9% | 94.6% | 82.5% | not claimed | 0.80 is the Dice level a cleared product used |
| Does it find the organ when it is there? | 99.8% | 99.1% | 98.1% | 88.6% | A cleared product used "missed in under 15%" |
| Is it better than a baseline model? (Dice gain over TransUNet, same images) | +0.016 | +0.031 | +0.104 | not claimed | Zero = no gain |
| Does it draw the organ on images that are not of the abdomen? (breast images) | 73.6%, weak | 84.8%, weak | 37.2%, weak | 13.4% | Should be near 0% |

*Table 1. Headline results of model R4, strong and weak. Rows 1 to 4: test split (liver n = 1,617
images, kidney n = 1,063, gallbladder n = 268, stomach n = 367). Row 5: 500 breast images that were
not in training. 95% confidence intervals are in Tables 3, 5, 6 and 7. Sources: value table record,
EXP-009 (test split results record) and false positive record (section "Sources").*

Three more points before the detail:

- **Against an outside human.** On public liver images with outlines by the publishing team (AUL),
  the model agrees with those outside annotators (Dice 0.923) about as well as our own labeler
  does (0.914). These images were used to choose the model version, so this is a first number, not
  a test result; the test is planned (section 4).
- **Our labels hold up.** Our labeler agrees with AUL's outside annotators (Dice 0.904 on 726
  images) about as well as our team agrees with itself (section 2).
- **Open question.** The model draws a small liver on 41.6% of the kidney views that carry no
  liver outline. Whether that liver is really there is not known yet (section 6).

## 1. What was tested, and how

- **Model.** One network gives one outline per organ for four organs. This report describes model
  R4, the primary one of the six recipes of
  [EXP-005](../../experiments/EXP-005-epic1-six-recipes-seed0.md) (six epic 1 recipes, one
  training run each). One other recipe is 0.002 Dice higher on the kidney; R4 is highest on liver,
  gallbladder and stomach. The baseline is recipe R1 (TransUNet, a widely used medical
  segmentation model).
- **Data.** Project dataset 261023. A sample is one image crop. There are 14,836 training samples,
  3,007 val samples and 2,168 test samples. The val split is used to choose the model version
  (the checkpoint: the training epoch whose weights are kept).
- **Our labelers' outlines.** Each test image has outlines drawn by our labeling team. Every Dice
  in sections 3, 5 and 7 is the overlap between the model's outline and that outline.
- **Intervals.** The main results carry a 95% confidence interval. On the test split it is a
  bootstrap over datasource groups (the groups are re-drawn 2,000 times), so it reflects how much
  results differ between origins of images. Shares printed without an interval have theirs in the
  source record.

## 2. How good are our labels

Every score in this report measures agreement with our labeling team. So the first question is how
consistent that team is. Two measurements exist without additional labeling.

| Comparison | Liver | Kidney | Stomach |
|---|---|---|---|
| The same image outlined twice inside one labeling project | 0.895 (0.876 to 0.912), n = 36 | 0.889 (0.853 to 0.919), n = 13 | 0.694 (0.614 to 0.765), n = 6 |
| The same image outlined in two labeling projects | 0.911 (0.904 to 0.918), n = 98 | 0.912 (0.903 to 0.920), n = 98 | no pairs |
| Our labeler against the outside annotators of AUL | 0.904 (0.898 to 0.909), n = 726 | not outlined by AUL | not outlined by AUL |

*Table 2. Agreement between two human outlines of the same image (outline Dice, mean with 95%
confidence interval from a bootstrap over image pairs, n = image pairs). AUL is a public liver set
whose 735 images are also in dataset 261023; its publishing team drew its own liver outlines. All
AUL images come from one datasource, so that interval is too narrow. Source: human lines record.*

What this shows:

- **Two human outlines agree at about 0.90 Dice on liver and kidney.** This is a human agreement
  level to compare the model with. It is not a ceiling for a model.
- **Our labeler matches an outside team.** The agreement with AUL's annotators is similar for
  normal livers (0.900, n = 100), benign masses (0.905, n = 200) and malignant masses (0.904,
  n = 426); no test of the difference was made. The team lead states that every labeling was done
  independently, without reference to earlier or public outlines (statement of 2026-12-10).
- **Stomach outlines vary between humans too:** 0.694 on 6 pairs.

Limits: the repeat outlines were not planned as a study; who drew each one is not recorded; almost
all repeat pairs are training or val images, not test images; the gallbladder has one repeat pair
only, so it has no human agreement level yet.

![Figure 5](anatomy_e1_value_report_figures/fig5_labeler_quality.svg)

*Figure 5. Agreement between two human outlines of the same image: our labeling team's repeat outlines per organ, and our labeler against AUL's annotators by image class (mean outline Dice with 95% confidence intervals; n = image pairs as in Table 2). Source: human lines record.*

## 3. Outline quality on unseen datasource groups

| Organ | Mean Dice (95% confidence interval) | n | Share with Dice 0.80 or more | Human agreement level (Table 2) |
|---|---|---|---|---|
| Liver | 0.907 (0.877 to 0.928) | 1,617 | 92.9% | 0.895 to 0.911 |
| Kidney | 0.910 (0.873 to 0.923) | 1,063 | 94.6% | 0.889 to 0.912 |
| Gallbladder | 0.838 (0.803 to 0.883) | 268 | 82.5% | none yet |
| Stomach | 0.618 (0.391 to 0.750) | 367 | not claimed | 0.694 (6 pairs) |

*Table 3. Model R4 against our labeling team's outlines on the test split (11 datasource groups
that gave no image to training). Source: value table record, EXP-009 (test split results record).*

- **Liver and kidney: the model's agreement with our labelers is in the same range as the agreement
  between two human outlines.** This compares ranges, not the same images: the human pairs come
  from other images than the test split.
- **Look-alike images change little.** 3 of the 11 test groups hold images that resemble training
  images. Without those 3 groups (1,669 images left) the scores are 0.908 (liver), 0.916 (kidney)
  and 0.831 (gallbladder): a change of at most 0.007.
- **Boundaries.** Within 5 pixels of the labelers' boundary lie 87.5% of the kidney boundary, 82.7%
  of the liver boundary and 88.9% of the gallbladder boundary; within 2 pixels 61.0%, 56.9% and
  60.5% (pixels of the model's 224 by 224 input). No reference line exists for these numbers yet.
- **Against the level of a cleared product.** A cleared abdominal product (K253366, a summary filed
  with the US regulator FDA) used Dice 0.80 as its acceptance level. Liver, kidney and gallbladder
  are above 0.80 with the whole 95% confidence interval. Without the 3 look-alike groups the
  gallbladder interval reaches down to 0.791. That product was tested on other images, so this is
  context, not a head-to-head result.

![Figure 1](anatomy_e1_value_report_figures/fig1_model_vs_labeler_dice.svg)

*Figure 1. Model R4 against our labelers' outlines on the test split, beside our labeling team's repeat outlines (mean Dice with 95% confidence intervals; n in the row labels). The repeat outlines are on other images than the test split. Sources: value table record, human lines record.*

![Figure 2](anatomy_e1_value_report_figures/fig2_dice_distribution.svg)

*Figure 2. Distribution of the Dice of single test images per organ for model R4, with the share at Dice 0.80 or more (95% confidence interval from a bootstrap over datasource groups). Source: per-image results of EXP-009 (test split results record).*

## 4. Against an outside human: the AUL liver images

AUL's images carry two human liver outlines: ours and the publishing team's. That allows a
three-way comparison on the same images.

| AUL images | n | Model against our labeler | Model against AUL's annotators | Our labeler against AUL's annotators |
|---|---|---|---|---|
| In the val split | 101 | 0.935 (0.924 to 0.944) | 0.923 (0.912 to 0.934) | 0.914 (0.900 to 0.926) |
| Left out of the sample file (never used) | 61 | 0.893 (0.856 to 0.918) | 0.903 (0.885 to 0.919) | 0.874 (0.853 to 0.893) |

*Table 4. Mean liver Dice between three outlines of the same AUL images: the model (R4), our
labeler, and AUL's annotators, with 95% confidence intervals from a bootstrap over images. The val
split is the split used to choose the model version, and it shares a datasource with 567 training
images: these rows are not a test result. All images are one datasource, so the intervals are too
narrow. Source: AUL three-way record.*

- **The model is about as close to the outside annotators as our own labeler is.** On the val
  images the model is 0.010 Dice closer (95% confidence interval +0.003 to +0.017, same images).
  The baseline R1 shows no such gain (-0.001).
- **This does not mean the model is closer to the truth.** It learned from our labeler's outlines
  on 567 other AUL images of the same datasource and may have learned how these images look.
- **The 61 images never used for training or for choosing the model version point the same way**
  (0.903 against 0.874). They were left out for image quality, so they are possibly harder images,
  and there are few.
- **Why this is not yet a test.** AUL gives no patient key, so a patient may be on both sides. The
  numbers are likely higher than on a new datasource; by how much is not known.
- **Planned test.** [DEC-193](../../decisions/DEC-193-epic1-public-hold-out-aul-group-to-test-sample-file-v4-retrain.md)
  (epic 1 public hold-out, proposed) trains the model again without any AUL image and then scores
  all 726 images once, against a level fixed in advance.

![Figure 4](anatomy_e1_value_report_figures/fig4_liver_on_aul_images.svg)

*Figure 4. Liver Dice between three outlines of the same AUL images: model R4, our labeler and AUL's annotators (mean with 95% confidence intervals from a bootstrap over images; val split n = 101, left out of the sample file n = 61). The val split was used to choose the model version and shares a datasource with 567 training images: not a test result. Source: AUL three-way record.*

## 5. Finding organs, and measuring the kidney

| Measure | Liver | Kidney | Gallbladder | Stomach |
|---|---|---|---|---|
| Organ present and found (sensitivity) | 99.8% (99.1 to 100), n = 1,617 | 99.1% (95.9 to 99.8), n = 1,063 | 98.1% (95.3 to 100), n = 268 | 88.6% (67.1 to 97.7), n = 367 |
| Length within 14.3% of the labelers' | no reference line | 89.3% (84.1 to 92.5), n = 1,053 | no reference line | not claimed |

*Table 5. Organ detection and kidney length for model R4 on the test split, with 95% confidence
intervals. An organ counts as found when the model draws at least 1 pixel of it. Length is the
longest axis of the outline; 14.3% is the acceptance band of a cleared kidney measurement product
(regulatory summary K253595, read on a mirror site). Source: EXP-009 (test split results record).*

- **Liver, kidney and gallbladder are rarely missed** (0.2%, 0.9% and 1.9% of the images that show
  them). A cleared anatomy-highlighting product used "missed in under 15%" (regulatory summary
  K232787, read on a mirror site; a product for another task, so the level is context).
- **Two caveats.** The count uses the 1-pixel rule. If an organ counts as found only when the model
  draws at least 1% of the image, the gallbladder is missed in 16.0%, above 15%. The stomach is
  missed in 11.4% (95% confidence interval 2.3% to 32.9%).
- **Kidney length: 9 in 10 within the band, median absolute difference 4.6%.** 1 kidney in 10 is
  outside the band (7.0% shorter than the labelers', 3.7% longer). The stricter form of that
  product's criterion is not met: the 95% limits of agreement (the range that holds 95% of the
  differences) are -21.8% to +16.1%, wider than plus or minus 14.3%. The settings differ (our
  reference is one labeler's outline on any kidney image; theirs was the mean of three sonographers
  on kidney exams), so the supported statement is "not shown yet".

![Figure 3](anatomy_e1_value_report_figures/fig3_organ_found_when_present.svg)

*Figure 3. Share of test images with the organ present on which model R4 draws at least 1 pixel of it (95% confidence intervals; n as in Table 5). Source: EXP-009 (test split results record).*

![Figure 7](anatomy_e1_value_report_figures/fig7_kidney_length_difference.svg)

*Figure 7. Difference between model R4's kidney length and our labelers', in percent of the labelers' length, on 1,053 test images; the shaded band is plus or minus 14.3%. Source: per-image results of EXP-009 (test split results record).*

## 6. Where the model draws more than the labeler

On 226 of the 543 test images that our labels call "liver absent" (41.6%), the model draws a
liver. 542 of these 543 images are kidney views, where a liver is often in the picture. The team
lead's reading is that the labeler left out livers that take a small part of the image, so the
model may be right where the label is not.

What the records show:

- **"Liver absent" means "no liver outline was drawn".** Every one of the 33,526 organ-absent labels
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

## 7. Better than a baseline model

| Gain of R4 over R1, same test images | Liver | Kidney | Gallbladder |
|---|---|---|---|
| Dice | +0.016 (+0.009 to +0.022) | +0.031 (+0.018 to +0.044) | +0.104 (+0.045 to +0.133) |
| Boundary within 2 pixels | +0.069 (+0.057 to +0.079) | +0.102 (+0.084 to +0.109) | +0.181 (+0.088 to +0.227) |
| Share of lengths within 14.3% | +0.059 (+0.040 to +0.093) | +0.061 (+0.034 to +0.092) | +0.154 (+0.126 to +0.234) |

*Table 6. Model R4 minus recipe R1 (TransUNet, one baseline) on the same test images, paired, with
95% confidence intervals. Every interval is above zero. Source: EXP-009 (test split results
record).*

The gain is largest for the gallbladder, the smallest organ. "R4 finds organs better than R1" is
not shown: those differences include zero for liver and kidney.

![Figure 6](anatomy_e1_value_report_figures/fig6_r4_minus_r1.svg)

*Figure 6. Model R4 minus the baseline R1 on the same test images: Dice, boundary agreement within 2 pixels and share of lengths within 14.3%, per organ, with 95% confidence intervals. Source: EXP-009 (test split results record).*

## 8. Weak points and limits

| Weak point | Number | What it means for use |
|---|---|---|
| Stomach outline | Dice 0.618 (0.391 to 0.750), n = 367; missed in 11.4% | No stomach claim |
| Images that are not of the abdomen | Liver drawn on 73.6% of 500 breast images and 96.1% of 77 thyroid images; kidney on 84.8% of the breast images | For upper-abdomen images only. No breast or thyroid image was in training, and the model has not learned to draw nothing on them |
| Organs drawn where the label says absent | Liver 41.6% (n = 543), stomach 28.6% (n = 1,512), gallbladder 5.9% (n = 1,495), kidney 4.9% (n = 718; 95% confidence interval 0% to 39.1%) | The 5% level of a cleared product is not met for liver and gallbladder, and not shown for the kidney. Liver: see section 6 |
| Gallbladder at a stricter detection rule | Missed in 16.0% when at least 1% of the image must be drawn | Small gallbladders get small outlines |
| Kidney length, strict criterion | Limits of agreement -21.8% to +16.1% | "Within 14.3%" is not shown (section 5) |
| One training run | One run (one random seed) per recipe | Differences between recipes smaller than the intervals are not established |
| One labeling team as reference | All test scores | "As good as a human reader" is not claimed; section 4 is the first step |
| Public images in training | 14.2% of the 14,836 training samples are exact copies of public images | "Trained on private data only" cannot be said |

*Table 7. Weak points of model R4, with their numbers. Test split unless stated; the breast and
thyroid images are from dataset 261023 (6 breast datasources, 1 thyroid datasource). Sources:
value table record, false positive record, EXP-009 (test split results record).*

![Figure 8](anatomy_e1_value_report_figures/fig8_false_positives.svg)

*Figure 8. Share of images on which model R4 draws an organ that the labels call absent (test split, top) and on breast and thyroid images (middle, bottom), at three minimum-area rules, with 95% confidence intervals; lower is better. No breast or thyroid image was in training. Source: false positive record.*

## 9. Size and speed

Model R4 has 91.4 million parameters and its weights take 366 MB. On a shared 2-core virtual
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
| Non-abdominal images as "draw nothing" training samples | Works on the largest weak point of Table 7 | A training decision |

*Table 8. Next steps and what each adds to the value case.*

## Example images

Images are patient data and are not part of this report. The notebook
`notebooks/data/e1-value-report-gallery.ipynb` shows example images with the outlines of the model,
our labeler and AUL's annotators on the project workstation. It picks the examples by a fixed rule
(the cases at the 10th, 50th and 90th percentile of Dice, and random ones), not by hand.

## Sources

| Record | What it holds | Code that computes it |
|---|---|---|
| [Value table record](anatomy_e1_value_table.md) | Test split scores per organ and per datasource group, detection rates, R4 against R1 | `notebooks/data/e1-value-table.ipynb` |
| [Human lines record](anatomy_e1_human_lines.md) | Repeat-labeling agreement, our labeler against AUL's annotators | `notebooks/data/e1-outline-human-lines.ipynb` |
| [EXP-009](../../experiments/EXP-009-epic1-test-split-axis-boundary-detection.md) (test split results record) | Kidney length, boundary agreement, detection rates beside levels fixed in advance | `scripts/eval_public.py`, `notebooks/data/e1-test-split-levels.ipynb` |
| [AUL three-way record](anatomy_e1_aul_val_three_way.md) | The model against two human outlines on AUL images | `notebooks/data/e1-aul-val-three-way.ipynb` |
| [False positive record](anatomy_e1_false_positive_rate.md) | How the organ-absent labels arose, non-abdominal images, minimum-area rules | `notebooks/data/e1-false-positive-rate.ipynb` |
| [EXP-005](../../experiments/EXP-005-epic1-six-recipes-seed0.md) (six recipes record) | The six training runs | training configs under `configs/train/` |

*Table 9. The records behind this report and the code in the repository that computes their
numbers.*

Not verified in this report: the three regulatory summaries (510(k) summaries: K253366 read at the
FDA site, K253595 and K232787 on a mirror site) were read by research agents and should be read
again at the source before any outside use.
