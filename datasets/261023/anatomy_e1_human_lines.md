# Epic 1 human reference lines: the labeler's repeat Dice, and the labeler's liver outline against AUL

[TASK-460](../../../backlog/tasks/task-460%20-%20Epic-1-human-reference-lines-for-organ-outlines-the-labelers-repeat-Dice-as-a-kept-record-and-the-labelers-liver-outlines-against-the-public-outlines-of-AUL-on-the-shared-images-DEC-190.md) (epic 1 human reference lines),
[DEC-190](../../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md) (epic 1 value case: six value claims with reference lines;
rule 3: stage A uses what exists), [DIS-109](../../discussions/DIS-109-epic1-value-case-prove-value-of-anatomy-model-with-numbers.md) (discussion of the epic 1 value case;
fact F2: AUL is inside our training data; fact F6: a human reference from our own labels, its Table 1),
[labeling_qa_measures.md](labeling_qa_measures.md) (labeling quality record, its Table 8: repeated images inside one project),
[breast_e9_outline_agreement.md](breast_e9_outline_agreement.md) (precedent: labeler against a public set's masks),
[AUL record](../../../docs/datasets/public/aul-liver-masses.md) (public liver set). Epic 1 = upper-abdomen anatomy segmentation
(liver, kidney, stomach, gallbladder) on dataset 261023 ([DEC-065](../../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md), epic 1 mission).

Aggregates only: no images, file names, paths, identifiers or polygon coordinates; small counts (1 to 4) are shown as they are
([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md), small counts in committed text). Exploratory: no model, no split made.

Computed on 2026-12-10 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md), plain style for local research) by
`notebooks/data/e1-outline-human-lines.ipynb` (code repo, branch `claude/dev02/data-t460-human-lines`; committed without outputs; runs top to bottom in about 1.5 minutes).
Tables read (the list of the task): label polygons and flags of 261023_plain, `taskcrops_df` (pixel hash, crop box, size, labeling project, task status),
the epic 1 sample file v3 (the file that lists the epic 1 samples with their train, val or test split), the data catalog (image membership of AUL), and the AUL annotation files (outline points, read in memory).
No table written, nothing copied, no image file of the project or of AUL opened or decoded (image sizes come from `taskcrops_df`).

## Method

- **Terms.** **Outline Dice** (proposed term T460-1) = Dice, 2|A and B| / (|A| + |B|), between two outlines of one organ on the same decoded image (equal `np_md5_c3`, the hash of the decoded pixels).
  A **repeat outline pair** = the outlines of one organ in two labeling tasks on the same image content: a **repeat labeling** (one labeling project twice; "same project" below) or a **cross-project repeat** (two labeling projects; "two projects" below), the glossary terms.
  **AUL** = the public liver set (735 images), Zenodo record 7272660, [doi:10.5281/zenodo.7272660](https://doi.org/10.5281/zenodo.7272660), as given in the [AUL record](../../../docs/datasets/public/aul-liver-masses.md) (its paper reference is unverified there).
- **Outlines.** The labeler's polygons (percent of the crop box) are drawn filled on the image grid with PIL, several polygons of one organ united;
  AUL points are image pixels. Both outlines must exist for a Dice; repeat outline pairs with one outline only are counted apart.
  **What the union rule means.** The drawing knows no holes: a polygon inside another is filled. Count of our outlines with more than one polygon (notebook, section 1; all outlines of images with repeat labeling, not only the pairs used): kidney 217 of 740, and in all 217 the polygons overlap and one lies inside another (hole-like or duplicate, not told apart); liver 1 of 1,080 (overlapping, none nested); stomach 1 of 165 (no overlap); gallbladder 0 of 438; our liver outlines of the AUL images 0 of 729. So the liver and gallbladder Dice are not affected by the rule, the stomach hardly, and the kidney Dice may be: if an inner polygon was meant as a hole, both outlines of a pair are filled alike, which raises or lowers their Dice by an amount not computed.
- **Intervals.** 95% confidence interval = percentile bootstrap over repeat outline pairs (Table 1) or over images (Table 4), 2,000 replicates, seed 0. Pairs and images are treated
  as independent, so the intervals are too narrow where images of one patient or one datasource repeat (the tables hold no patient identifier). Pairs are also not independent where an image content has three or more labeling tasks: 3 image contents have 3 labeling tasks (3 pairs each), 1,122 have 2, none has more; all 3 give organ rows.
- **Who drew the outlines.** The polygon and task tables hold project, task, annotation, group, point, label and x, y only: **no labeler, session or time**. So which person
  drew either outline of a pair, and whether it was the same person, is not recorded. The same-project set is read as test-retest (probably one labeler, not shown);
  the two-project set (project 2, anatomy outlines, with project 14, a later project with anatomy outlines and "checked" or "absent" answers) may be one person or two persons; the tables give no sign of an AI draft (an outline pre-drawn by a model, as in project 33) in either project, and the team lead stated on 2026-12-10 that every labeling work was done independently, without referring to any previous labeling, so the second outline was drawn without the first.

## Table 1: outline Dice of repeat outline pairs, per organ and pair set

| Organ | Pair set | Pairs with both outlines (n) | Pairs with one outline only | Mean Dice (95% confidence interval) | Median | 10th to 90th percentile | Lowest | Mean, one-outline pairs counted as 0 |
|---|---|---|---|---|---|---|---|---|
| liver | same labeling project (2 and 2) | 36 | 5 | 0.895 (0.876 to 0.912) | 0.907 | 0.824 to 0.952 | 0.705 | 0.786 |
| kidney | same labeling project | 13 | 4 | 0.889 (0.853 to 0.919) | 0.908 | 0.812 to 0.946 | 0.749 | 0.680 |
| stomach | same labeling project | 6 | 2 | 0.694 (0.614 to 0.765) | 0.697 | 0.593 to 0.792 | 0.546 | 0.521 |
| gallbladder | same labeling project | 1 | 0 | 0.890 (one pair, no interval) | 0.890 | - | 0.890 | 0.890 |
| liver | two labeling projects (2 and 14) | 98 | 0 | 0.911 (0.904 to 0.918) | 0.915 | 0.862 to 0.950 | 0.772 | 0.911 |
| kidney | two labeling projects | 98 | 0 | 0.912 (0.903 to 0.920) | 0.926 | 0.847 to 0.955 | 0.795 | 0.912 |

Caption: Dice between two outlines of the same image in 261023, per organ and pair set (95% confidence interval: percentile bootstrap over repeat outline pairs; n per row). The same-project pairs are two outlines inside project 2 (anatomy outlines), 67 organ rows in all (56 with both outlines, 11 with one); the two-project pairs are one outline in project 2 and one in project 14. No pair has a labeling task of project 33 (the notebook counts pairs by project).
**Reproduction of fact F6 of DIS-109:** liver 0.895 (36 pairs) against 0.895, kidney 0.889 against 0.889, stomach 0.694 against 0.698, gallbladder 0.890 against 0.891, two-project liver 0.911 and
kidney 0.912 against 0.911 and 0.912 (all within 0.005; the small stomach difference is the drawing routine, PIL here and OpenCV there). The gallbladder has one pair.
The "one outline only" pairs may mean "not labeled": the labeling projects have no "absent" answer.

## Table 2: split of each pair's image in the epic 1 sample file (repeat outline pairs with both outlines)

| Organ, pair set | train | val | test | not in the sample file |
|---|---|---|---|---|
| liver, same project (36) | 21 | 5 | 3 | 7 |
| kidney, same project (13) | 12 | 0 | 1 | 0 |
| stomach, same project (6) | 1 | 2 | 2 | 1 |
| gallbladder, same project (1) | 0 | 0 | 1 | 0 |
| liver, two projects (98) | 85 | 13 | 0 | 0 |
| kidney, two projects (98) | 85 | 13 | 0 | 0 |

Caption: epic 1 split of the image of each pair (sample file v3; n per row). No pair has its two labeling tasks in different splits. The one-outline-only pairs are in train (kidney 1, stomach 1),
val (kidney 1) or outside the sample file (liver 5, kidney 2, stomach 1). Mostly train and val images; 7 pairs are test images (liver 3, stomach 2, kidney 1, gallbladder 1), so the repeat lines are almost entirely not on the test images of the model.

## Table 3: AUL annotation schema (counts)

Each AUL image has up to three outline files, each one polygon (a list of `[x, y]` points in image pixels; 2,102 files, all of that structure; 4 to 32 points per file):

| AUL class | Images | `liver` files | `mass` files | `outline` files |
|---|---|---|---|---|
| Normal | 100 | 100 | 0 | 100 |
| Benign | 200 | 200 | 200 | 200 |
| Malignant | 435 | 432 | 435 | 435 |

Caption: AUL images and files per annotation kind (n = 735 images). Median points per file: `liver` 16, `mass` 13, `outline` 10.

**Mapping to our liver class (by geometry only; no image looked at).** All 735 AUL images are exact copies of 735 distinct images of 261023 (735 of 735 pixel hashes found; the crop box is the whole image in all 5,241 labeling tasks on these images (asserted in the notebook for the project 2 tasks used);
all 735 have an annotated task in project 2, the only project holding an anatomy outline of them).

- `liver` is taken as the liver outline (geometry only, not documented by AUL): median area 9.7% (Normal), 14.5% (Benign) and 23.6% (Malignant) of the image, against 9.5%, 14.7% and 21.2% for our liver outline; median Dice of our liver outline against it 0.925.
- **The AUL liver outline includes the mass area, by geometry:** the `mass` outline lies inside the `liver` outline in all 632 images that have both (share of mass area inside: minimum 1.000; 0 images below 0.99). So "liver joined with mass" equals "liver alone" on every image, and the second row of Table 4 repeats the first.
  Whether AUL's annotators meant it so is not documented, and whether our liver outline includes a mass is not recorded; our outline has about the same area as AUL's (medians above), consistent with including it.
- `outline` is not the liver: it contains the `liver` outline in all 732 images that have a liver file (minimum share 0.999), its median area is 32 to 49% of the image, and our liver outline against it has median Dice 0.596.
  What it marks (for example the scanned field) is **unknown**: the Zenodo description says only "outlines, livers, and liver mass regions" and the paper was not read. It is not used.
- **Unknown:** how AUL's annotators were instructed, how many drew, and whether a clinician checked the outlines. Three malignant images have no `liver` file; our labeler has no liver outline on 6 malignant images; these 9 images have no Dice.

## Table 4: outline Dice of our labeler's liver outline against the AUL `liver` outline

| Subset of AUL images | Images (n) | Mean Dice (95% confidence interval) | Median | 10th to 90th percentile | Lowest |
|---|---|---|---|---|---|
| All images with both outlines | 726 | 0.904 (0.898 to 0.909) | 0.925 | 0.827 to 0.961 | 0.309 |
| AUL class Normal | 100 | 0.900 (0.888 to 0.911) | 0.916 | 0.845 to 0.951 | 0.557 |
| AUL class Benign | 200 | 0.905 (0.896 to 0.915) | 0.923 | 0.832 to 0.963 | 0.624 |
| AUL class Malignant | 426 | 0.904 (0.896 to 0.911) | 0.929 | 0.819 to 0.961 | 0.309 |
| Epic 1 split train | 564 | 0.905 (0.899 to 0.911) | 0.926 | 0.831 to 0.960 | 0.309 |
| Epic 1 split val | 101 | 0.914 (0.900 to 0.926) | 0.933 | 0.854 to 0.966 | 0.557 |
| Epic 1 split test | 0 | no AUL image | - | - | - |
| Not in the epic 1 sample file | 61 | 0.874 (0.853 to 0.893) | 0.901 | 0.757 to 0.952 | 0.610 |
| Normal, train | 83 | 0.903 (0.891 to 0.913) | 0.917 | 0.843 to 0.952 | 0.690 |
| Normal, val | 13 | 0.883 (0.822 to 0.923) | 0.905 | 0.859 to 0.946 | 0.557 |
| Normal, not in the sample file | 4 | 0.902 (0.886 to 0.922) | 0.898 | 0.884 to 0.924 | 0.881 |
| Benign, train | 152 | 0.911 (0.902 to 0.920) | 0.929 | 0.842 to 0.963 | 0.624 |
| Benign, val | 31 | 0.905 (0.883 to 0.924) | 0.912 | 0.837 to 0.968 | 0.697 |
| Benign, not in the sample file | 17 | 0.857 (0.806 to 0.900) | 0.912 | 0.716 to 0.961 | 0.641 |
| Malignant, train | 329 | 0.903 (0.895 to 0.911) | 0.929 | 0.820 to 0.960 | 0.309 |
| Malignant, val | 57 | 0.925 (0.910 to 0.939) | 0.944 | 0.870 to 0.967 | 0.622 |
| Malignant, not in the sample file | 40 | 0.879 (0.857 to 0.899) | 0.895 | 0.785 to 0.941 | 0.610 |

Caption: Dice per image between our labeler's liver outline (project 2) and the AUL `liver` outline; 95% confidence interval: percentile bootstrap over images (n per row; rows overlap). **Liver joined with mass gives exactly the same numbers in every row** (the mass lies inside the liver outline in all 632 images
with a mass file), so it is not repeated. The AUL images in the epic 1 sample file are 567 train and 101 val samples (3 train images lack a Dice: no outline on one side), none in test; 67 AUL images (17 Benign, 46 Malignant, 4 Normal) are not in the sample file (why they were left out of the sample build was not checked). The small cells (Normal val 13, Normal not in the file 4) are rough.

## Could our outlines depend on AUL's outlines or on an AI draft?

- **What the tables show.** The only labeling project with an anatomy outline of an AUL image is project 2 (anatomy outlines, 735 of 735 tasks annotated). None of the AUL images sits in the AI-draft projects (project 33, "Liver Ultrasound Anatomy (AI drafts)", and project 35, its image-level check on the same images: 0 labeling tasks); project 2's flag table
  has no AI verdict label (project 33's has `ai_correct`, `ai_almost`, `changed`); the task status `draft` does not occur on these images. So the tables give no sign of an AI draft in project 2.
- **Copy of AUL's points: ruled out.** In 0 of 726 images do half or more of our vertices lie within 1 pixel of an AUL liver vertex (median share 0.0); the vertex counts are equal in 32 of 726 images (4.4%); no image has Dice above 0.99, and 24 of 726 (3.3%) are above 0.97.
- **Seeing AUL's outlines or another draft: ruled out by the team lead (2026-12-10).** The tables record neither what the labeler was shown, nor who drew, nor when (no time column), so they alone show "not a copy", not "drawn blind". The team lead, who ran the labeling, stated on 2026-12-10: every labeling work was done independently, without referring to any previous labeling. So our liver outlines of the AUL images were drawn without AUL's outlines and without an earlier outline or draft, and the Dice of Table 4 is an agreement between independently drawn outlines. This rests on the team lead's statement, not on a table.

## Limits

- All 735 AUL images come from one datasource of 261023 (1 datasource; 735 images), and AUL has no patient identifier here: the 95% confidence intervals treat images as independent and are too narrow; a bootstrap by datasource is not possible.
- 668 of the 735 AUL images are in the epic 1 train and val samples (the labeler's outlines there are training labels of the model): this is label against label, not model against label, and no AUL image is in the test split.
  So the AUL line is a human agreement line on mostly train images, beside, not paired with, a model's test Dice.
- Repeat lines come from 56 repeat outline pairs inside project 2 and 98 liver and 98 kidney pairs across projects 2 and 14, on different images from the AUL line; the three liver lines are not a paired test.
- Dice treats a boundary slip on a large organ lightly; no boundary metric is computed here. One labeler is assumed, not shown, in the same-project set. Kidney holes: see the union rule in Method.

## Statements

Each sentence below is supported by the numbers above; the caveat travels with it; the section is the notebook's. Every 95% confidence interval below is too narrow: images of one datasource (and possibly one patient) are treated as independent.

1. **Two outlines of the same liver, drawn in one labeling project by an unknown labeler or labelers, overlap at a mean Dice of 0.895** (n = 36 repeat outline pairs, 95% confidence interval 0.876 to 0.912; Table 1). Caveats: these are unplanned repeats (the same image labeled twice inside project 2); 5 more pairs have a liver outline in only one of the two, so the mean counts pairs with both (0.786 if those count as 0); 26 of 36 pairs are train or val images, 3 test, 7 outside the sample file; 3 image contents with 3 labeling tasks make some pairs dependent. Notebook section 1.
2. **The same repeat labeling gives a mean Dice of 0.889 for the kidney** (n = 13, 95% confidence interval 0.853 to 0.919) **and 0.890 for the gallbladder** (n = 1, one pair, no interval). Caveats: unplanned repeats by an unknown labeler or labelers; 12 of the 13 kidney pairs are train images (1 test); 4 kidney pairs have one outline only; the kidney union rule may fill hole-like polygons (Method). Notebook section 1.
3. **For the stomach, two outlines of the same image overlap at a mean Dice of 0.694** (n = 6, 95% confidence interval 0.614 to 0.765; 2 more pairs with one outline only). Caveats: unplanned repeats, unknown labeler or labelers; 6 pairs is a rough line, and 4 of the 6 are val or test images (val 2, test 2; train 1, outside the sample file 1); its mean sits at about the 0.70 stomach bar of DEC-065 (epic 1 mission: the stomach Dice bar of 0.70), with an interval that spans it. Notebook section 1.
4. **Across two labeling projects (cross-project repeat), two outlines of the same image overlap at a mean Dice of 0.911 for the liver and 0.912 for the kidney** (n = 98 each; 95% confidence intervals 0.904 to 0.918 and 0.903 to 0.920). Caveats: the two outlines may be by one person or two persons, each drawn without the other (the team lead, 2026-12-10); all 98 images are train (85) or val (13). Notebook section 1.
5. **Our labeler's liver outline overlaps with the liver outline of AUL's own annotators at a mean Dice of 0.904** (n = 726 images, 95% confidence interval 0.898 to 0.909; median 0.925). Caveats: one datasource and no patient identifier, so the interval is too narrow; who AUL's annotators were, how many, their instructions and whether a clinician checked the outlines are unknown to us; that the AUL liver outline includes the mass area comes from geometry only; the outlines were drawn independently: the tables rule out copying points (Dice above 0.99 on 0 images), and the team lead stated on 2026-12-10 that every labeling work was done without referring to any previous labeling; 726 of 735 images (9 lack an outline on one side). Notebook sections 2 (schema, match) and 3.
6. **The overlap is similar for normal, benign and malignant livers** (mean Dice 0.900, n = 100; 0.905, n = 200; 0.904, n = 426; the 95% confidence intervals overlap; no test was made). Caveat: the AUL liver outline includes the mass area by geometry; our outline has about the same area; joining liver and mass changes no number. Notebook section 3.
7. **On the epic 1 val split the labeler-against-AUL liver mean Dice is 0.914** (n = 101, 95% confidence interval 0.900 to 0.926); **on train 0.905** (n = 564, 95% confidence interval 0.899 to 0.911). Caveat: no AUL image is in the test split, so there is no AUL line on test images; the 61 AUL images outside the sample file overlap less (0.874, 95% confidence interval 0.853 to 0.893), reason not checked. Notebook section 3.
8. **The three liver lines lie within 0.016 of each other** (0.895 repeat labeling in one project, 0.911 cross-project repeat, 0.904 against AUL; their 95% confidence intervals 0.876 to 0.912, 0.904 to 0.918 and 0.898 to 0.909 overlap). Caveat: three image sets, not a paired test; none of the lines is a ceiling for a model. Notebook sections 1 and 3.
