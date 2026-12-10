# Epic 9: normal breast ultrasound images in public sets (counts per set, from public metadata only)

[TASK-474 (epic 9: find normal breast ultrasound images in public sets)](../../../backlog/tasks/task-474%20-%20Epic-9-find-normal-breast-ultrasound-images-in-public-sets-for-the-normal-against-abnormal-test-and-validation-counts-per-public-set-if-too-few-propose-a-new-split-DEC-186-rule-16.md) for [DEC-186 (epic 9 metrics)](../../decisions/DEC-186-epic9-metrics.md). Date: 2026-12-10. Agent: `dev02/data-t474-normal-images`.

**Status: descriptive, from dataset pages and papers; nothing downloaded, no image opened, no table of the project read; nothing is decided here.** No confidence intervals except the two stated in section "Answer" (normal approximation, my estimate). Reporting checklists (CLAIM, STARD): not applicable, no model is trained or tested.

Terms: a *normal image* is an image whose source class ([epic 9 terms](../../../docs/glossary/epic9-breast-ultrasound-diagnosis.md): the class a datasource states for it) is normal: a breast scan with no lesion. A *public set* is a collection published by others and kept apart from the project datasets ([DEC-074](../../decisions/DEC-074-project-dataset-and-public-image-collection.md)). A *datasource group* is a group of datasources that share images; the fold record ([fold 1 record](../261023/breast_e9_folds.md)) names them A to J.

## Answer

1. **A test split with at least 50 normal images exists in public sets that are in no training role: yes, one set.** BUS-UCLM (Spain, Mendeley Data, DOI 10.17632/7fvgj4jsp7.3) has 419 normal images from 35 of its 38 patients, and the project does not hold it. It also has 174 benign and 90 malignant images, so it passes the test-split minimum of 50 per class (rule 8 of [DEC-175](../../decisions/DEC-175-epic9-dataset-preparation-splitting.md), epic 9 dataset preparation and splitting).
2. **A validation split of at least 50 more normal images from a different set: not shown.** The one candidate is BCMID (Egypt, Zenodo): 50 patients are labelled normal (BI-RADS 1) in its public table, but its record does not give the number of ultrasound images per patient. 50 images need exactly 1 ultrasound image per normal patient or more; that is **unverified**. Every other set found either repackages BUSI or BUS-UCLM, has no normal images, mixes normal with benign, or has no stated source.
3. **So the answer to the user's question is: partly.** A test split yes; a validation split with normal images from a different set is possible but not confirmed. The project's own 70 normal images cannot give both: a new split of project data alone moves the 70 and adds none, and 70 is less than 50 + 50.
4. **Precision.** Specificity 0.80 on 419 images: 95% confidence interval about plus or minus 0.04 per image; on 50 images about plus or minus 0.11; on the project's 70: about plus or minus 0.09 (normal approximation, per image, this record's estimate). The BUS-UCLM interval is too narrow: its 419 images come from 35 patients (3 to 26 per patient, median 11), so the images of one patient are not independent, and the true interval is wider by an amount I did not estimate.

## Table 1. Public sets with normal images, or checked for them

| Public set | Normal images | How "normal" was established | Licence (as stated) | Host, size | In the project / overlap with BUSI |
|---|---|---|---|---|---|
| **BUS-UCLM** ([paper, DOI 10.1038/s41597-025-04562-3](https://doi.org/10.1038/s41597-025-04562-3); [data, DOI 10.17632/7fvgj4jsp7.3](https://doi.org/10.17632/7fvgj4jsp7.3)) | 419 of 683 images; 38 patients, 35 of them with at least 1 normal image (2 patients have only normal images) | "Scans of normal tissue were included" from the same sessions as the lesions; masks by two radiologists; lesions confirmed by biopsy; how the normal scans were confirmed is not stated | data: CC BY 4.0 (paper text and [Mendeley record](https://data.mendeley.com/public-api/datasets/7fvgj4jsp7)); the paper itself is CC BY-NC-ND 4.0. Two licence statements; recorded, not a blocker ([DEC-143](../../decisions/DEC-143-public-sets-no-licence-usable.md)) | Mendeley Data; PNG, 768 x 1024, converted from DICOM; size not seen (Kaggle copy 673,743,789 bytes, [Kaggle](https://www.kaggle.com/datasets/orvile/bus-uclm-breast-ultrasound-dataset)); frames from video: not stated | No (not in the inventory record of downloaded sets). Hospital General de Ciudad Real, 2022 to 2023; BUSI is from Cairo, so no overlap expected (unverified: no image comparison) |
| **BCMID** ([Zenodo, DOI 10.5281/zenodo.19402690](https://doi.org/10.5281/zenodo.19402690)) | 50 patients with BI-RADS 1 and pathology label "Normal", of 332 patients (my count of the public table `BCMID_annotations.tsv`, 8,904 bytes, read from the record); ultrasound images per patient: not given | BI-RADS category per patient (1 = negative); who assigned it and how is not stated; the paper of the set was not found | CC BY 4.0 ([record](https://zenodo.org/api/records/19402690)) | Zenodo; one zip of 12,941,046,854 bytes (ultrasound and mammograms together); image format not stated | No. Ayady Almostakbal Hospital, Alexandria; no overlap expected (unverified) |
| **BUSI** (Kaggle copy and others) | 133 (project holds 70 after one image per duplicate group) | not stated; the audit list marks 27 normal images as armpit ([study](../../literature/epic9-breast-ultrasound-public-sets-benchmark-study.md), section B1) | CC0 on Kaggle ([Kaggle](https://www.kaggle.com/datasets/aryashah2k/breast-ultrasound-images-dataset)) | Kaggle, 204 MB | Yes: this is BUSI (datasource group B). |
| **BUSI repackages**: Zenodo curated BUSI ([DOI 10.5281/zenodo.21128640](https://doi.org/10.5281/zenodo.21128640), 629 images); Zenodo curated BUSI ([DOI 10.5281/zenodo.19047973](https://doi.org/10.5281/zenodo.19047973), from the study); Kaggle and Hugging Face copies; IEEE DataPort DOI 10.21227/436j-4m39 (BUSI plus a private set) | none new | as BUSI | CC BY 4.0 / CC0 / mixed | Zenodo, Kaggle, Hugging Face, IEEE DataPort | Adds nothing: copies of BUSI |
| **BUSI inside BUS-CoT** and **BrEaST** | 133 (BUS-CoT field "negative", a copy of BUSI) and 4 (BrEaST: "images with no tumor at all", second-hand from a [Kaggle description](https://www.kaggle.com/datasets/omarsherifrabie/combined-breast-cancer-ultrasound-dataset)) | not stated | BUS-CoT CC BY 4.0; BrEaST CC BY 4.0 (TCIA, [DOI 10.7937/9WKK-Q141](https://doi.org/10.7937/9WKK-Q141)) | figshare; TCIA | BUS-CoT: copy of BUSI. BrEaST: sealed public test set, 4 images ([DEC-186](../../decisions/DEC-186-epic9-metrics.md), consequence "Where the specificity of rule 16 can be measured"). Neither helps |
| **Kaggle "Breast Ultrasound normal abnormal Dataset"** ([Kaggle](https://www.kaggle.com/datasets/jameswoodmed/breast-ultrasound-normal-abnormal-dataset)) | 2,000 PNG in a folder "normal_images" (and 6,000 in "abnormal"), file list read | no description, no source named | CC BY 4.0 | Kaggle, 105,155,165 bytes (about 13 KB per image) | Not usable as it stands: 2,000 exceeds every real normal source found (BUSI 133, BUS-UCLM 419, BrEaST 4), so it is augmented, a mixture or from a set I did not find (unverified which) |
| **BUVFM demo set** ([Zenodo, DOI 10.5281/zenodo.20901196](https://doi.org/10.5281/zenodo.20901196)) | none separable: video class 0 is "BI-RADS 1 to 2, normal examinations or benign findings" | BI-RADS | CC BY 4.0 | Zenodo; videos | Frames from video, normal mixed with benign: no |
| **BUS-Large** ([KTH, DOI 10.71775/kth.kxrjk-gq496](https://doi.org/10.71775/kth.kxrjk-gq496)) | not stated; the file list is not public (403) | harmonised labels from 21 public sets | CC BY 4.0 | KTH repository | It repackages public sets, so its normal images are those of BUSI and BUS-UCLM (unverified); adds nothing |

Caption: Table 1. Public breast ultrasound sets that give normal images, or that I checked for them, as stated on their dataset pages, papers and file lists on 2026-12-10. Counts are as the source states them, except where "my count" is said. All sources are public; no image, archive or project table was read. BUS-BRA and BUSI_WHU have no normal images (the [inventory record](breast_e9_inventory.md)); UDIAT, Rodtook and OASBUD have none by Table 3 of the BUS-UCLM paper ([PMC11814256](https://pmc.ncbi.nlm.nih.gov/articles/PMC11814256/)); the Chinese report set has no class label. BUS-CoT's other "none" pathology values mean no value, not normal.

## What I looked at

Zenodo, DataCite, Kaggle (search and file lists), Hugging Face, figshare, Mendeley Data, GitHub, the KTH repository, Europe PMC and the PubMed Central open-data text of the BUS-UCLM paper. The searches covered "normal" and "healthy" with "breast ultrasound" and the general title search for datasets. Not covered: IEEE DataPort and Science Data Bank file lists, Chinese-language repositories, sets behind a data use agreement. The search is therefore a sample, not proof that no other set exists.

## Facts about BUS-UCLM that matter for a split

- **Normal images sit in lesion patients.** 33 of the 35 patients with normal images also have benign or malignant images (paper Table 1). The normal images are other views of the same sessions, so lesion and normal images of one patient go to one role (a split by patient, which the set's four-letter patient codes allow).
- **Patients: 38.** A split into test and validation by patient leaves about 19 patients each, with a normal-image count per side that I did not compute. The set is therefore best used whole as one datasource group.
- **Case mix:** one hospital, one scanner (Siemens ACUSON S2000, one probe), 2022 to 2023. The set was used in a benchmark where its image-level split leaked ([study](../../literature/epic9-breast-ultrasound-public-sets-benchmark-study.md), section B3).

## What stays unknown before a download

1. BCMID: the ultrasound images per patient, in particular for the 50 normal patients, and whether its folders hold other views or video frames.
2. Duplicates: whether BUS-UCLM or BCMID images also appear in BUS-CoT's web and paper-figure datasources or in other sets (needs a perceptual hash, so image content; not done here).
3. How BUS-UCLM's normal scans were confirmed, and whether any are normal tissue next to a lesion in the same view.
4. The licence of BUS-UCLM (two statements; neither blocks use under DEC-143).

## Proposal, only for the case that BCMID does not give 50 normal images

The rules of the fold record stay as they are until the user decides. This is a proposal, not a change; no split, fold file or config is touched. Counts come from the fold record ([Table 1 and Table 3 there](../261023/breast_e9_folds.md)) and Table 1 above.

| Role | Datasource groups today (fold 1) | Normal images today | Proposed addition | Normal images after |
|---|---|---|---|---|
| train | A to G, J (B holds the 70) | 70 | none | 70 |
| validation | I (BUSI_WHU) | 0 | I plus a new group K (BUS-UCLM, 419 normal, 174 benign, 90 malignant) | 419 |
| test | H (BUS-BRA) | 0 | H as today; the normal-image measure also on B (70) and, in its own fold, on K | 0, 70 or 419 depending on the fold |

- **Departs from:** rule 10 (the validation split is one whole datasource group) of DEC-175: validation becomes two whole groups, I and K (in the fold that holds out K, I and B). Also rule 8 (list of candidate test groups: K is added) and admission of a public set one by one (rule 3 of [DEC-168](../../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md), the epic 9 mission).
- **The 70 normal images:** not moved and none added by this proposal; K adds 419 and needs a download and an admission, each its own decision. A re-split of project data alone (moving the 70 between test and validation) gives 70 normal images in all and cannot reach 50 + 50.
- **Cost to reverse:** low before any run (a role column in a new fold file; fold files are new tables, [DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md)), high after training runs that used the validation split.
- **Best alternative:** if BCMID turns out to hold 50 or more normal ultrasound images, use K as the test split and BCMID as a second new group for the validation split; this keeps rule 10 in form (one whole group). It needs the same decisions.

## Questions for the user

1. Admit BUS-UCLM as a new datasource group and download it from Mendeley Data (the one set that gives a test split). Recommendation: yes. Best alternative: wait for the BCMID count first. Cost to reverse: low.
2. Allow one read of the zip directory of BCMID (a range request to the end of the file, no image content) to count ultrasound images of the 50 normal patients. It is a partial download of an archive, so it needs your ok. Recommendation: yes. Alternative: download the whole 12.9 GB zip, which is not needed for the count.
