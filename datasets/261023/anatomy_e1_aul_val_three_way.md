# Epic 1 model against two human liver outlines on the AUL images: model against our labeler, model against AUL's annotators, our labeler against AUL's annotators

[TASK-470 (epic 1 AUL images, three-way liver comparison)](../../../backlog/tasks/task-470%20-%20Epic-1-AUL-images-of-the-val-split-liver-the-model-against-our-labeler-and-against-AULs-annotators-beside-our-labeler-against-AULs-annotators.md),
[DEC-190 (epic 1 value case: six value claims with reference lines, three stages)](../../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md),
[anatomy_e1_human_lines.md](anatomy_e1_human_lines.md) ([TASK-460](../../../backlog/tasks/task-460%20-%20Epic-1-human-reference-lines-for-organ-outlines-the-labelers-repeat-Dice-as-a-kept-record-and-the-labelers-liver-outlines-against-the-public-outlines-of-AUL-on-the-shared-images-DEC-190.md): our labeler against AUL, the match and the outline geometry reused here),
[EXP-005 (epic 1, six recipes R1 to R6 at seed 0)](../../experiments/EXP-005-epic1-six-recipes-seed0.md),
[AUL record](../../../docs/datasets/public/aul-liver-masses.md) (AUL: public liver set, 735 images with liver and mass outlines by its own annotators).
Epic 1 = upper-abdomen anatomy segmentation (liver, kidney, stomach, gallbladder) on dataset 261023. R4 = DINOv3 ConvNeXt-B with MLP decoder (primary recipe), R1 = TransUNet (baseline recipe), both of EXP-005, checkpoint selected on val ([DEC-076](../../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md), epic 1 metrics, rule 3).

Aggregates only: no images, file names, sample numbers, image hashes or identifiers; small counts (1 to 4) are shown as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md), small counts in committed text). Writing standard: [docs/writing.md](../../../docs/writing.md). **Exploratory** (no pass level, no hypothesis fixed in advance).

Computed on 2026-12-10 on `261023_plain` by `notebooks/data/e1-aul-val-three-way.ipynb` (code repo, branch `claude/dev02/data-t470-aul-val-three-way`; committed without outputs; it runs in three stages: (1) val and outside the sample file, both recipes (`T470_SPLITS=val,outside`, about 5 minutes); (2) train, R4 only (`T470_SPLITS=train T470_RECIPES=R4`, about 13 minutes); (3) R1 on train (`T470_SPLITS=train T470_RECIPES=R1`, about 15 minutes), **not run**; one call with all splits and both recipes would need about 35 minutes; the parameter cell at the top holds the run folders, the sample file and the list of splits, so the same notebook scores a later run).
**Tables and folders read** (the list of the task; nothing written, no table, no cache, nothing under a data root, the public data root or the runs root): the epic 1 sample file v3 of `261023_plain`; `taskcrops_df`; the label polygon table (our labeler's liver outlines, project 2); the label flag table (quality-skip flags of the AUL images, counts only); the data catalog (image membership of AUL); AUL's liver outline files (point lists, read in memory); of the runs R4 and R1, the run files (`recipe.json`, `meta.json`, `eval/best.json`, `checkpoints/best.pt`) and the val per-sample records of the selected epoch. The images were read by the training input pipeline in memory only; no image was opened, rendered or described by an agent.

## Question

How well does the epic 1 model's liver outline agree with each of two human outlines of the same images, and how does that compare with how well the two humans agree with each other? The images are the AUL images of 261023 with both a liver outline by our labeler and one by AUL's annotators. The user chose the val split for now.

## Setup

- **Images and outlines.** As in the human lines record: the 735 AUL images are exact copies of 735 images of 261023; the crop box of each is the whole image. Our labeler's outline = polygons of project 2 (anatomy outlines), drawn filled (PIL), several polygons united. AUL's outline = its `liver` files (a polygon in image pixels; it includes the mass area, by geometry, as shown in the human lines record). The model's liver = the pixels whose argmax class is liver.
- **Grid.** **Crop pixels of the labeling task** (here the whole image) for all three pairs. The model's liver map (224 x 224, the model's input grid) is put back on the crop by nearest-neighbour resize, the inverse of the stretch resize the input pipeline uses (the recipes use `stretch`, not `fit`; the notebook asserts it). Table 6 repeats the three pairs on the input grid (both human outlines resized to 224 x 224, nearest) as a sensitivity check.
- **Model path.** The training input pipeline (`TaskSamples`, unaugmented, normalisation `percentile_v1`, input 224 x 224), `build_run_model` (checkpoint of the epoch selected on val: R4 epoch 15, R1 epoch 30), CPU, `torch.inference_mode`, batch 8, in memory. The sample file is reduced in memory to the samples of AUL images before the reader is built (same rows and same per-sample code; the sha256 of the whole file equals the runs'). Images outside the sample file go through the same code with an empty target.
- **Dice.** 2 x overlap / (|A| + |B|) per image; a model with no liver pixel would count 0 (it did not happen: 0 of 726 images for R4, 0 of 162 images for R1). The pair labeler against AUL's annotators is an **outline Dice** (proposed term T460-1: Dice between two outlines of one organ on the same image, as in the human lines record); the two model pairs are plain Dice between a predicted mask and an outline, not outline Dice. Mean with a 95% confidence interval from a percentile bootstrap over images (2,000 replicates, seed 0); median; share of images with Dice at least 0.80 and at least 0.90. **All 735 AUL images are one datasource and AUL has no patient key (below), so images are treated as independent and every interval is too narrow.**
- **Which images.** n = images with both outlines, per row: val 101, train 564, outside the sample file 61 (726 of 735 AUL images; 3 train images lack AUL's outline, 6 outside images lack our labeler's; the same match as the human lines record). Outside the sample file means the image is not among the 20,011 samples of the epic 1 sample file, so neither the model nor the checkpoint selection saw it. **Why 67 AUL images are outside it (61 of them with both outlines):** every one of the 67 carries a quality-skip flag (a skip flag with a value above 0 in the label flag table, in at least one labeling project: bad image quality 54 images, low dimension 9, anatomy unclear 4, not ultrasound 4, not liver 2; 6 images carry two kinds), and so do all 61 with both outlines; 0 of the 668 AUL images in the sample file carry one (skips for other disease, small liver and no organ found are not counted: they occur on sample-file images). This fits exclusion flag Q (quality-skip fact item) of the candidate rule behind the sample file ([anatomy_e1_candidates.md](anatomy_e1_candidates.md)); the builder's exact list of skip labels was read from no table (the candidate table is not on this task's list), so the match is by counts, not by the builder's rule. Not the reason: the crop's shorter side (0 of 67 below 224 px, flag S) and a missing outline (all 61 have our liver outline, so not flag G).
- **Paired differences.** Same images, per-image difference, bootstrap over images (as above): (A) model-against-labeler minus labeler-against-AUL; (B) model-against-AUL minus labeler-against-AUL.

## Results

### Table 1. Reproduction checks (acceptance 3)

| Check | This notebook | Reference | Difference | Limit |
|---|---|---|---|---|
| Labeler against AUL, val, n = 101, mean Dice | 0.9135 | 0.914 (human lines record, Table 4) | -0.0005 | 0.005 |
| Labeler against AUL, train, n = 564 | 0.9052 | 0.905 | +0.0002 | 0.005 |
| Labeler against AUL, outside the sample file, n = 61 | 0.8743 | 0.874 | +0.0003 | 0.005 |
| R4 model against labeler, val, n = 101, mean liver Dice of the pipeline (input grid, the sample's own target) | 0.93543 | 0.93544 (EXP-005 val records, epoch 15, same samples) | -0.00001 (largest per-sample difference 0.00011) | 0.001 |
| R1, same | 0.92293 | 0.92293 (epoch 30) | +0.00001 (largest per-sample difference 0.00050) | 0.001 |
| R4 on train, n = 564, same | 0.95440 | 0.95440 (EXP-005 train records, epoch 15, same samples) | +0.00000 (largest per-sample difference 0.00025) | 0.001 |

Caption: reproduction checks (mean Dice, n per row). All limits are met. The EXP-005 value of a sample is the Dice on the 224 x 224 input grid against the sample's pipeline target; our labeler's project 2 outline, resized to that grid, equals the pipeline target (Dice 1.000 on all 101 val images and all 564 train images, 0 images below 0.99), so the two use the same outline. The main numbers (crop grid) differ from the input-grid value by -0.0003 (R4) and -0.0002 (R1) on val: the grid, nothing else.

### Table 2. Mean Dice of the three pairs per split (95% confidence interval: percentile bootstrap over images; crop grid)

| Split and recipe | Images (n) | Model against our labeler | Model against AUL's annotators | Our labeler against AUL's annotators (outline Dice) |
|---|---|---|---|---|
| **val, R4** | 101 | 0.935 (0.924 to 0.944) | 0.923 (0.912 to 0.934) | 0.914 (0.900 to 0.926) |
| val, R1 | 101 | 0.923 (0.911 to 0.934) | 0.912 (0.899 to 0.924) | 0.914 (0.900 to 0.926) |
| train, R4 (seen in training, no evidence) | 564 | 0.954 (0.952 to 0.956) | 0.917 (0.912 to 0.923) | 0.905 (0.899 to 0.911) |
| outside the sample file, R4 | 61 | 0.893 (0.856 to 0.918) | 0.903 (0.885 to 0.919) | 0.874 (0.853 to 0.893) |
| outside the sample file, R1 | 61 | 0.879 (0.848 to 0.904) | 0.889 (0.868 to 0.907) | 0.874 (0.853 to 0.893) |

Caption: Mean liver Dice per image, three pairs, on the same images in each row (95% confidence interval: percentile bootstrap over images, too narrow because the images are one datasource and may share patients). Train row for R1 was not run (R1 takes about 1.6 s per image on this CPU: 15 minutes for 564 images, more than one call allows; the notebook runs it with `T470_RECIPES=R1`). The labeler-against-AUL column is the same in the rows of one split (it does not depend on the model). The val split is the checkpoint-selection split and shares a datasource with 567 train images, so the val rows are not a test result.

### Table 3. Median and shares of images with Dice at least 0.80 and 0.90

| Split, recipe, pair | n | Median Dice | Share at least 0.80 | Share at least 0.90 |
|---|---|---|---|---|
| val, R4, model against labeler | 101 | 0.950 | 0.980 | 0.881 |
| val, R4, model against AUL | 101 | 0.934 | 0.950 | 0.792 |
| val, labeler against AUL | 101 | 0.933 | 0.950 | 0.733 |
| val, R1, model against labeler | 101 | 0.940 | 0.950 | 0.792 |
| val, R1, model against AUL | 101 | 0.927 | 0.931 | 0.713 |
| train, R4, model against labeler | 564 | 0.958 | 1.000 | 0.972 |
| train, R4, model against AUL | 564 | 0.940 | 0.950 | 0.741 |
| train, labeler against AUL | 564 | 0.926 | 0.940 | 0.691 |
| outside, R4, model against labeler | 61 | 0.932 | 0.902 | 0.705 |
| outside, R4, model against AUL | 61 | 0.917 | 0.902 | 0.656 |
| outside, R1, model against labeler | 61 | 0.921 | 0.836 | 0.623 |
| outside, R1, model against AUL | 61 | 0.912 | 0.918 | 0.525 |
| outside, labeler against AUL | 61 | 0.901 | 0.836 | 0.508 |

Caption: Median Dice and the share of images at or above two Dice levels, same images as Table 2. The levels 0.80 and 0.90 are descriptive cut points, not pass levels.

### Table 4. Paired differences of mean Dice (same images; 95% confidence interval: percentile bootstrap over images)

| Split and recipe | Images (n) | (A) model against labeler minus labeler against AUL | (B) model against AUL minus labeler against AUL | (C) model against labeler minus model against AUL |
|---|---|---|---|---|
| **val, R4** | 101 | +0.022 (0.013 to 0.030) | +0.010 (0.003 to 0.017) | +0.012 (0.004 to 0.020) |
| val, R1 | 101 | +0.009 (-0.003 to 0.019) | -0.001 (-0.012 to 0.009) | +0.010 (0.003 to 0.018) |
| train, R4 (seen in training, no evidence) | 564 | +0.049 (0.044 to 0.055) | +0.012 (0.010 to 0.014) | +0.037 (0.032 to 0.042) |
| outside the sample file, R4 | 61 | +0.019 (-0.006 to 0.037) | +0.029 (0.015 to 0.045) | -0.011 (-0.036 to 0.010) |
| outside the sample file, R1 | 61 | +0.004 (-0.017 to 0.022) | +0.014 (-0.005 to 0.034) | -0.010 (-0.030 to 0.008) |

Caption: Differences of the per-image Dice of Table 2 (column C is the difference of the two model columns). Intervals too narrow (one datasource). No test and no correction for the number of comparisons: read as descriptive. The val split is the checkpoint-selection split and shares a datasource with 567 train images, so the val rows are not a test result.

### Table 5. By AUL image class: mean Dice (95% confidence interval), then the shares of images with Dice at least 0.80 and at least 0.90

| Split, recipe | Class (n) | Model against labeler | Model against AUL | Labeler against AUL |
|---|---|---|---|---|
| val, R4 | Normal (13) | 0.920 (0.875 to 0.949); 0.923 and 0.923 | 0.905 (0.873 to 0.931); 0.923 and 0.769 | 0.883 (0.822 to 0.923); 0.923 and 0.538 |
| val, R4 | Benign (31) | 0.920 (0.894 to 0.940); 0.968 and 0.806 | 0.912 (0.884 to 0.935); 0.935 and 0.710 | 0.905 (0.883 to 0.924); 0.935 and 0.613 |
| val, R4 | Malignant (57) | 0.947 (0.939 to 0.954); 1.000 and 0.912 | 0.934 (0.921 to 0.945); 0.965 and 0.842 | 0.925 (0.910 to 0.939); 0.965 and 0.842 |
| val, R1 | Normal (13) | 0.910 (0.863 to 0.939); 0.923 and 0.846 | 0.906 (0.882 to 0.928); 1.000 and 0.538 | 0.883 (0.822 to 0.923); 0.923 and 0.538 |
| val, R1 | Benign (31) | 0.918 (0.900 to 0.934); 0.968 and 0.677 | 0.903 (0.877 to 0.926); 0.935 and 0.645 | 0.905 (0.883 to 0.924); 0.935 and 0.613 |
| val, R1 | Malignant (57) | 0.928 (0.911 to 0.942); 0.947 and 0.842 | 0.919 (0.902 to 0.934); 0.912 and 0.789 | 0.925 (0.910 to 0.939); 0.965 and 0.842 |
| train, R4 | Normal (83) | 0.950 (0.945 to 0.954); 1.000 and 0.976 | 0.908 (0.897 to 0.918); 0.940 and 0.651 | 0.903 (0.891 to 0.913); 0.952 and 0.663 |
| train, R4 | Benign (152) | 0.950 (0.946 to 0.954); 1.000 and 0.947 | 0.923 (0.913 to 0.932); 0.961 and 0.757 | 0.911 (0.902 to 0.920); 0.961 and 0.704 |
| train, R4 | Malignant (329) | 0.957 (0.955 to 0.959); 1.000 and 0.982 | 0.917 (0.909 to 0.925); 0.948 and 0.757 | 0.903 (0.895 to 0.911); 0.927 and 0.693 |
| outside, R4 | Normal (4) | 0.929 (0.912 to 0.938); 1.000 and 1.000 | 0.905 (0.883 to 0.928); 1.000 and 0.500 | 0.902 (0.886 to 0.922); 1.000 and 0.500 |
| outside, R4 | Benign (17) | 0.891 (0.849 to 0.929); 0.882 and 0.588 | 0.911 (0.885 to 0.933); 0.941 and 0.647 | 0.857 (0.806 to 0.900); 0.706 and 0.588 |
| outside, R4 | Malignant (40) | 0.890 (0.838 to 0.923); 0.900 and 0.725 | 0.900 (0.875 to 0.919); 0.875 and 0.675 | 0.879 (0.857 to 0.899); 0.875 and 0.475 |
| outside, R1 | Normal (4) | 0.892 (0.829 to 0.925); 0.750 and 0.750 | 0.879 (0.849 to 0.909); 1.000 and 0.250 | 0.902 (0.886 to 0.922); 1.000 and 0.500 |
| outside, R1 | Benign (17) | 0.880 (0.838 to 0.918); 0.765 and 0.588 | 0.897 (0.865 to 0.923); 0.882 and 0.588 | 0.857 (0.806 to 0.900); 0.706 and 0.588 |
| outside, R1 | Malignant (40) | 0.877 (0.837 to 0.910); 0.875 and 0.625 | 0.886 (0.860 to 0.908); 0.925 and 0.525 | 0.879 (0.857 to 0.899); 0.875 and 0.475 |

Caption: mean Dice per AUL image class (normal, benign, malignant), crop grid; each cell holds the mean (95% confidence interval; n = images of the class, in the first column), then the share of images at Dice 0.80 or more and the share at 0.90 or more. Normal in val (13) and outside the sample file (4) are rough. The labeler-against-AUL column is an outline Dice. The val split is the checkpoint-selection split and shares a datasource with 567 train images, so the val rows are not a test result.

### Table 6. Sensitivity: the three pairs on the model's input grid (224 x 224), mean Dice (95% confidence interval)

| Split, recipe | Images (n) | Model against labeler | Model against AUL | Labeler against AUL |
|---|---|---|---|---|
| val, R4 | 101 | 0.935 (0.924 to 0.945) | 0.924 (0.912 to 0.934) | 0.914 (0.900 to 0.926) |
| val, R1 | 101 | 0.923 (0.911 to 0.934) | 0.913 (0.899 to 0.925) | 0.914 (0.900 to 0.926) |
| train, R4 | 564 | 0.954 (0.953 to 0.956) | 0.918 (0.912 to 0.923) | 0.905 (0.899 to 0.911) |
| outside, R4 | 61 | 0.893 (0.856 to 0.918) | 0.904 (0.885 to 0.919) | 0.874 (0.853 to 0.893) |
| outside, R1 | 61 | 0.879 (0.848 to 0.904) | 0.889 (0.868 to 0.907) | 0.874 (0.853 to 0.893) |

Caption: Same pairs as Table 2 with both human outlines resized to the model's input grid. The grid changes no mean by more than 0.001, so the choice of the crop grid does not matter here. The val split is the checkpoint-selection split and shares a datasource with 567 train images, so the val rows are not a test result.

## What AUL tells about patients (counts only)

AUL gives **no patient key** we can read: the annotation files hold only point lists (no key); the catalog rows of the 735 AUL images hold no patient identifier (0 of 735), no source split and no external image identifier; the sample file holds one datasource group for all 668 AUL samples (train and val: 1 group). So the number of patients, and whether val and train images belong to the same patient, **cannot be counted**. AUL is a collection of 735 images; it is likely, but not shown, that several images come from one patient.

## Limits (acceptance 4)

- **Not a test result; likely higher than on a new datasource (by how much is not known).** The 101 val AUL images come from the same datasource as 567 AUL train samples of the epic 1 sample file, and the val split is drawn by image (the split record), so the same patient may be on both sides (not countable, above). The checkpoint of each recipe was selected on val. The training labels of these 567 train images are our labeler's outlines. All of this makes the val agreement with our labeler and with AUL's annotators likely higher than it would be on a new datasource (by how much is not known). No AUL image is in the test split ([DEC-190](../../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md) rule on AUL: AUL is no test set).
- **Train row: seen in training, no evidence.** The model was fitted to our labeler's outlines of the 564 train images, so the model-against-labeler column there (0.954) shows how well it fits its training labels. The model-against-AUL column there (0.917) uses outlines the model never saw but images it did.
- **Outside the sample file (61 images).** Neither training nor checkpoint selection used them, so this row is the nearest to unseen images, but it is 61 images from the same datasource, left out of the sample build because each carries a quality-skip flag (Method); these images also agree less between our labeler and AUL (0.874). Rough, not a test.
- **One datasource, no patient key:** every interval is too narrow; a bootstrap by datasource or patient is not possible.
- **AUL's annotators:** how many drew, their instructions and whether a clinician checked the outlines are unknown; its liver outline includes the mass area by geometry only. Our labeler's outlines were drawn independently of AUL's outlines (team lead, 2026-12-10, as in the human lines record), not from a table.
- **Dice treats a boundary slip on a large organ lightly;** no boundary metric is computed. The model's outline is a class map on 224 x 224 put back on the crop by nearest-neighbour resize; this changes the means by at most 0.0003.
- **R1 train row not run** (time per call); R1 has no train row.

## Statements

### Table 7. Statements the numbers support (part A) and statements they do not (part B)

| # | Statement | Number, n, 95% confidence interval | Caveat that must travel with it | Notebook section |
|---|---|---|---|---|
| A1 | On the 101 val AUL images the R4 model's liver outline agrees with our labeler's at a mean Dice of 0.935, and with AUL's own annotators' at 0.923. | 0.935 (0.924 to 0.944) and 0.923 (0.912 to 0.934), n = 101 | Not a test result, likely higher than on a new datasource (by how much is not known): val images, checkpoint selected on val, same datasource as 567 train images, same patient may be on both sides. Intervals too narrow | 3, 4 |
| A2 | On these images R4 agrees with AUL's annotators slightly better than our labeler does: the difference is +0.010 (0.003 to 0.017). | (B) +0.010 (0.003 to 0.017), n = 101 | The model learned from our labeler's outlines on 567 AUL images of the same datasource and may have learned their appearance, so this is not "the model is closer to the truth". Interval too narrow; no correction for the number of comparisons (3 differences per row) | 4 |
| A3 | On val R4 agrees with our labeler better than our labeler agrees with AUL's annotators: +0.022 (0.013 to 0.030). | (A) +0.022 (0.013 to 0.030), n = 101 | The model was trained on our labeler's outlines, so agreement with that labeler is expected to be higher; not a comparison of readers | 4 |
| A4 | R1 (baseline) is not distinguishable from our labeler against AUL on val: model-against-AUL minus labeler-against-AUL is -0.001 (-0.012 to 0.009). | R1, n = 101 | Exploratory; R1 selected on val too | 4 |
| A5 | On the 61 AUL images outside the sample file R4 agrees with our labeler at 0.893 and with AUL's annotators at 0.903; our labeler and AUL's annotators agree at 0.874. | n = 61: 0.893 (0.856 to 0.918), 0.903 (0.885 to 0.919), 0.874 (0.853 to 0.893) | Each carries a quality-skip flag, which is why it is outside the sample file (Method); one datasource; rough | 4 |
| A6 | The grid does not matter: crop-grid and input-grid means differ by at most 0.001. | Table 6 against Table 2 | None beyond the grid definition | 3, 4 |
| B1 | "The model is as good as a clinician or an independent reader on new datasources." | Not supported | No test image (no AUL image is in the test split); AUL's annotators are one reference of unknown training; val and train share a datasource | - |
| B2 | "The model beats our labeler." | Not supported | Our labeler's outline has no better reference than AUL's, and the model's training labels are our labeler's; a higher Dice against AUL is within what the same-datasource training can give | - |
| B3 | "val and train images are of different patients." | Cannot be counted | No patient key in AUL's files or the catalog; val is drawn by image | - |
| B4 | Anything about kidney, stomach or gallbladder, or about the mass. | Not computed | AUL has liver and mass outlines only; this record is liver only | - |

Caption: each statement with its numbers, the caveat that must travel with it, and the notebook section (`e1-aul-val-three-way.ipynb`: 1 images and match; 2 model; 3 checks; 4 results). Part B lists what cannot be said. The val split is the checkpoint-selection split and shares a datasource with 567 train images, so the val rows are not a test result.
## Open questions

1. R1 on the train images was not run (15 minutes, more than one call). Run it later with `T470_RECIPES=R1 T470_SPLITS=train` if the train row of R1 is wanted; it is marked "no evidence" anyway.
2. Grid and outline choices are the closest to the human lines record (crop pixels, project 2 liver, AUL `liver`); the input-grid sensitivity (Table 6) shows they do not change the means.
3. For a later run in which the AUL images are in the test split: change the run folders, the sample file and the split list in the parameter cell of the notebook (asked by the lead); the check against EXP-005 records then uses the test records if `eval/test_e<epoch>_samples.jsonl` exists.
