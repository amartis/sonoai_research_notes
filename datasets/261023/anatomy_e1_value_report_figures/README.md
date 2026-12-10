# Epic 1 value report: figures

[TASK-472](../../../../backlog/tasks/task-472%20-%20Epic-1-value-report-notebook-that-draws-the-reports-charts-from-aggregate-numbers-and-per-sample-records-saved-as-vector-files-beside-the-report.md) (epic 1 value report, notebook that draws the charts; code repo board), [DEC-190 (epic 1 value case: six value claims with reference lines, three stages)](../../../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md). Eight charts (SVG, 16 cm wide), drawn by `notebooks/data/e1-value-report-figures.ipynb` (code repo; committed without outputs; rerun to rewrite these files and this index). Aggregates only: no image, file name, sample number or identifier.

Epic 1 = upper-abdomen anatomy segmentation (liver, kidney, stomach, gallbladder) on dataset 261023. **R4** = DINOv3 ConvNeXt-B with an MLP decoder (the project's primary model); **R1** = TransUNet (the baseline); **AUL** = a public liver ultrasound set with liver outlines by its publishing team. **Test split** = 2,168 samples in 11 datasource groups that are in neither train nor val. **95% confidence interval**: as named in each caption. **Dice** = overlap of two outlines, 0 (none) to 1 (identical).

Colours (the same in all eight charts, colour-blind-safe, Okabe-Ito): blue = model R4; orange = baseline R1 (reserved, not drawn in these charts); bluish green = our labeler against a repeat of their own outlines; reddish purple = our labeler against AUL's annotators. Context for every test-split chart: 508 of the 2,168 test samples (23.4%) have a near-duplicate image in train or val; without the 3 datasource groups that hold 499 of them the liver, kidney and gallbladder scores move by less than 0.01 (value table record, statement A7). Dots: values; whiskers: 95% confidence intervals; the value is printed at each mark; a Dice axis that does not start at 0 says where it starts.

## Figure 1

File: `fig1_model_vs_labeler_dice.svg`

Title in the chart: Model R4's Dice against our labelers' outlines on unseen test images, beside our labeler's Dice against a repeat of their own outlines.

Caption: Mean Dice per organ of the primary model (model R4) against our labelers' outlines on the epic 1 test split (2,168 samples from 11 datasource groups that are in neither train nor val; n per row = test images with the organ). Blue dots: R4. Green squares: our labeler's outlines against a repeat of their own outlines of the same image inside one labeling project (n = repeat outline pairs); green diamonds: the repeat across two labeling projects (liver and kidney only). The gallbladder repeat is a single pair (no interval). Whiskers: 95% confidence interval (the model: cluster bootstrap over the 11 test datasource groups; the repeats: bootstrap over pairs, too narrow because pairs are treated as independent). The dashed green line carries the one-project repeat value up to the model's row. The two numbers come from different images: the repeats are mostly train and val images, so this is a reference line, not a paired test. The Dice axis starts at 0.30.

Sources of every number (record, table or statement):

- `anatomy_e1_human_lines.md`: Table 1, same labeling project (n = repeat outline pairs with both outlines)
- `anatomy_e1_human_lines.md`: Table 1, two labeling projects (n = pairs)
- `anatomy_e1_value_table.md`: Table 2, all 11 groups, W1 (mean Dice of organ-present samples)

## Figure 2

File: `fig2_dice_distribution.svg`

Title in the chart: Most liver, kidney and gallbladder outlines reach a Dice of 0.80 or more on unseen test images; most stomach outlines do not.

Caption: Distribution of the per-image Dice of the primary model (R4) against our labelers' outline on the epic 1 test split, per organ (n = test images with the organ; bins of 0.05; bar height = share of the organ's images). Dark bars: Dice 0.80 or more; the dashed line marks 0.80. The printed share (95% confidence interval: cluster bootstrap over the 11 test datasource groups) is the record's; the bars are computed from the per-sample records, and the notebook asserts that the computed shares equal the record at 3 decimals. An image with no predicted pixel counts as Dice 0. The level 0.80 is a descriptive cut point, not a pass level.

Sources of every number (record, table or statement):

- `anatomy_e1_value_table.md`: Table 5, R4, Dice at least 0.80
- the shape of the bars: per-sample records of the [TASK-465](../../../../backlog/tasks/task-465%20-%20Epic-1-test-split-through-the-public-test-entry-point-kidney-and-liver-long-axis-limits-of-agreement-in-percent-a-boundary-metric-per-organ-and-organ-detection-false-positive-and-false-negative-rates-against-levels-set-in-advance-DEC-190.md) test split run (R4), computed in the notebook (section 4)

## Figure 3

File: `fig3_organ_found_when_present.svg`

Title in the chart: When the organ is in the image, the model draws it in 89% to 99.8% of unseen test images; the stomach is lowest.

Caption: Sensitivity of the primary model (R4) on the epic 1 test split: the share of test images with the organ present in which the model draws the organ (n = images with the organ, per organ). Filled dots: any predicted pixel counts. Hollow dots: the stricter rule that the predicted area is at least 1% of the crop. Whiskers: 95% confidence interval (cluster bootstrap over the 11 test datasource groups). The axis starts at 0.40.

Sources of every number (record, table or statement):

- `anatomy_e1_value_table.md`: Table 2, all 11 groups, sensitivity
- `anatomy_e1_value_table.md`: Table 5, R4, sensitivity, area at least 1% of crop

## Figure 4

File: `fig4_liver_on_aul_images.svg`

Title in the chart: On AUL liver images the model's outline against each human outline, and the two human outlines against each other.

Caption: Mean Dice of the liver outline on the images of AUL (a public liver set whose images are also in dataset 261023) for three pairs: the primary model (R4) against our labeler, R4 against AUL's own annotators, and our labeler against AUL's annotators (outline Dice). Top block: the val split (n = 101 images); bottom block: the AUL images outside the epic 1 sample file (n = 61 images, each carrying a quality-skip flag, so neither training nor checkpoint selection used them). The train row is not shown. Whiskers: 95% confidence interval by bootstrap over images; too narrow, because all AUL images are one datasource and may share patients. The val split is the checkpoint-selection split and shares a datasource with 567 train images, so the val rows are not a test result. Our labeler's outlines were drawn independently of AUL's (statement of the team lead, 2026-12-10). The Dice axis starts at 0.80.

Sources of every number (record, table or statement):

- `anatomy_e1_aul_val_three_way.md`: Table 2, R4 rows (val; outside the sample file), mean Dice

## Figure 5

File: `fig5_labeler_quality.svg`

Title in the chart: Our labeler agrees with a repeat of their own outlines at a Dice of 0.69 (stomach, 6 pairs) to 0.91, and with AUL's annotators at about 0.90 for every image class.

Caption: Outline Dice (mean over pairs or images) between two outlines of the same organ on the same image. Green: our labeler against a repeat of their own outline, inside one labeling project (squares; n = repeat outline pairs per organ) and across two labeling projects (diamonds). Purple: our labeler's liver outline against the liver outline of AUL's annotators, for all images with both outlines (n = 726) and by AUL image class (normal 100, benign 200, malignant 426). Whiskers: 95% confidence interval by bootstrap over pairs or images (too narrow: independence assumed). The gallbladder has one pair, shown without an interval. Which person drew each outline is not recorded. The repeat pairs are mostly train and val images. The Dice axis starts at 0.50.

Sources of every number (record, table or statement):

- `anatomy_e1_human_lines.md`: Table 1, same labeling project (n = pairs)
- `anatomy_e1_human_lines.md`: Table 1, two labeling projects (n = pairs)
- `anatomy_e1_human_lines.md`: Table 4 (n = images with both outlines)

## Figure 6

File: `fig6_r4_minus_r1.svg`

Title in the chart: On the same test images R4 is ahead of R1 on Dice, boundary and length for liver, kidney and gallbladder; for the stomach every interval includes 0.

Caption: Paired differences, model R4 (DINOv3 ConvNeXt-B) minus model R1 (TransUNet baseline), on the same epic 1 test images, all 11 test datasource groups. Top: mean Dice (n = test images with the organ). Middle: surface Dice within 2 pixels of the model's 224 x 224 input grid, the share of boundary pixels of both outlines that lie within 2 pixels of the other outline (same n; pixels, not millimetres). Bottom: the share of longest-axis lengths within plus or minus 14.3% of our labelers' (n = images with both lengths). Right of the vertical line, R4 is higher. Whiskers: 95% confidence interval of the paired cluster bootstrap over the 11 groups (the same drawn groups for both recipes). One training run per recipe (seed 0); R1 may be undertrained. The stomach Dice difference is +0.014 in this source and +0.013 in the value table (CPU against GPU arithmetic).

Sources of every number (record, table or statement):

- `EXP-009-epic1-test-split-axis-boundary-detection.md`: Table 9, all 11 groups, Dice (the stomach is +0.013 in VT Table 4: CPU against GPU run)
- `EXP-009-epic1-test-split-axis-boundary-detection.md`: Table 9, all 11 groups, share within plus or minus 14.3%; n = R4 samples with both lengths (Table 5)
- `EXP-009-epic1-test-split-axis-boundary-detection.md`: Table 9, all 11 groups, surface Dice, 2 px

## Figure 7

File: `fig7_kidney_length_difference.svg`

Title in the chart: Model R4's kidney length is within 14.3% of our labelers' in 89% of unseen test images; the misses are more often too short than too long.

Caption: Distribution of the relative difference between the longest axis of the primary model's (R4) kidney outline and of our labelers' outline, in crop pixels, on the epic 1 test split (n = 1,053 test images with a kidney outline and both axes; 10 more have no predicted kidney and are left out; 1 lie outside the axis range). Bars of 2.5 percentage points, bar height = share of images. Shaded band: plus or minus 14.3%, the level of a published kidney-length test (K253595, read on a mirror of the FDA summary only: unverified); dark bars lie in the band. The printed share within the band and its 95% confidence interval (cluster bootstrap over the 11 test datasource groups) are the record's; the bars are computed from the per-sample records and the notebook asserts that the computed shares equal the record at 3 decimals. The 95% limits of agreement of the record (-21.8% to +16.1%) lie outside the band: a tail of about one image in ten decides them. One labeler's outline is the reference; a longest axis of an outline is not a measured length.

Sources of every number (record, table or statement):

- `EXP-009-epic1-test-split-axis-boundary-detection.md`: Table 10, all 11 groups, kidney, within plus or minus 14.3%
- `EXP-009-epic1-test-split-axis-boundary-detection.md`: Table 10, kidney, point value
- `EXP-009-epic1-test-split-axis-boundary-detection.md`: Table 5, kidney, crop pixels
- the shape of the bars: per-sample records of the TASK-465 test split run (R4), computed in the notebook (section 4)

## Figure 8

File: `fig8_false_positives.svg`

Title in the chart: How often model R4 draws an organ that is not in the image (lower is better): on organ-absent test images, and on breast and thyroid images.

Caption: False positive rate of the primary model (R4): the share of images in which the model counts as drawing the organ, under three rules (at least 1 predicted pixel; predicted area at least 1% of the crop; at least 5% of the crop; lighter to darker bars). Top: epic 1 test images where the organ is absent in the labels (n per organ; 95% confidence interval by cluster bootstrap over the 11 test datasource groups; "absent" means a finished labeling task without an outline of the organ, so the rate depends on those labels). Middle: 500 breast images from 6 datasources, none in training (cluster bootstrap over the 6 datasources). Bottom: 77 thyroid images from 1 datasource that is in training with other images (Wilson interval, samples treated as independent). Breast and thyroid images are not abdominal: they show that the model has no "not an abdominal view" behaviour, not its rate on abdominal images. A bar of 0.000 means no image in the sample. Lower is better.

Sources of every number (record, table or statement):

- `anatomy_e1_false_positive_rate.md`: Table 4, R4, cluster bootstrap over 11 test datasource groups
- `anatomy_e1_false_positive_rate.md`: Table 7, R4, Wilson interval (one datasource)
- `anatomy_e1_false_positive_rate.md`: Tables 7 (1 pixel) and 8 (1% and 5% floors), R4, cluster bootstrap over 6 breast datasources
