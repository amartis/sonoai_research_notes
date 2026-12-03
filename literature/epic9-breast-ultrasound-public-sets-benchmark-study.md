# Breast ultrasound: public sets, benchmarks, open models and cleared products (study for epic 9)

- **Date:** 2026-12-03.
- **Written by:** a Claude Sonnet agent in an `/assist` session (the research-assistant session type of
  [DEC-167](../decisions/DEC-167-assist-session-type-research-assistant.md), theory mode), at the user's request.
- **For:** epic 9 (breast ultrasound diagnosis). The epic's mission is not yet decided. This study gives the
  facts for three choices: what to train on, what to hold out, and what to compare against.
- **Nothing is decided here.** Section F is a short list of leads, not a decision.
- **How the sources were checked.** Every number below was read on the page or paper named in
  [Sources](#sources), on 2026-12-03, by script (public record interfaces, open-access full text, the
  FDA 510(k) summary PDFs). "Read" means the text itself; "record only" means a repository record
  (DataCite, Zenodo, Mendeley, Kaggle) that I read but whose paper I did not; "search summary" means I saw
  a web-search summary only. Anything not read at the source is marked **unverified**.
- **Patient data.** No dataset, image or project table was downloaded, opened or read ([DEC-052](../decisions/DEC-052-privacy-covers-images-tables-readable-after-asking.md), the rule that
  images are patient data and tables need an ask). Only public metadata pages and papers were read.
  Working files were kept in the session scratchpad, not in the repo.

## Terms and abbreviations

- **BUS:** breast ultrasound. **BI-RADS:** Breast Imaging Reporting and Data System (a 1 to 5 risk scale for
  a finding; 4A, 4B, 4C split category 4). **ABUS:** automated 3D breast ultrasound.
- **BUSI:** Breast Ultrasound Images dataset (Cairo, 780 images), see
  [busi-breast-kaggle.md](../../docs/datasets/public/busi-breast-kaggle.md). **BUS-BRA:** see
  [bus-bra.md](../../docs/datasets/public/bus-bra.md). **BUSI-WHU:** see
  [busi-whu.md](../../docs/datasets/public/busi-whu.md). **BUS-CoT:** see
  [bus-cot.md](../../docs/datasets/public/bus-cot.md).
- **Epic 4 census:** the earlier study of public ultrasound sets,
  [breast and thyroid note](epic4-public-ultrasound-datasets-notes/breast_thyroid_datasets.md) (checked
  2026-11-25 and 2026-11-26). This study extends it and does not repeat its basics.
- **Image-level split:** images of one patient or lesion can fall in both training and test. **Patient-level
  split:** all images of one patient stay on one side. **Group split:** images of one duplicate group stay
  together.
- **AUC:** area under the ROC curve (1.0 perfect, 0.5 chance). **Dice, IoU:** overlap of a predicted and a
  true outline (1.0 perfect). **MRMC:** multi-reader multi-case study, in which several readers read the same
  cases with and without the software. **AUC_LROC:** AUC of the location-specific ROC (a reader must also
  point at the lesion). **510(k):** the US FDA route for clearing a device as equivalent to an earlier one.
  **CADx:** computer-aided diagnosis. **DUA:** data use agreement. **CC BY / BY-NC / BY-SA:** Creative
  Commons Attribution / plus NonCommercial / plus ShareAlike.
- **Re-upload:** the same files posted again by someone who is not the author, often on Kaggle or
  Hugging Face (HF).

## 0. Summary

1. **New public sets (section A).** I found 11 breast ultrasound collections that are not in
   `docs/datasets/public/` and are not in the epic 4 census (Table 1; a twelfth row, BUS-CoT, is already recorded). The largest is
   **BUS-Large** (2026, Royal Institute of Technology KTH, Sweden; "more than 21,00" [sic] images joined from 21
   public sets, CC BY 4.0). It is a re-mix of public sets, so it is a de-duplication risk, not new data.
2. **Best-documented independent data** is still small. **BrEaST** (256 patients, follow-up or core biopsy as
   reference, BI-RADS descriptors, 5 scanners) and **BUS-BRA** (1,875 images, 1,064 patients, biopsy-proven, 4
   scanners, ready 5-fold and 10-fold lists) are the strongest. **BUS-CoT** is the largest (11,439 images,
   4,838 patients) but its test split is by lesion, not patient.
3. **BUSI is unsafe as a benchmark as published.** A 2023 letter lists 155 images (19%) that copy another
   image, 70 axilla images, at least 19 questionable labels and 8 images present in both benign and malignant
   [1]. BUSI has no patient id. With a random image split about 32.5% of test images (37 of 115) have a
   duplicate or same-patient image in training (1,000 random splits) [3]. Dice fell from 0.751 to 0.714 to 0.721
   when duplicates were removed [4].
4. **Patient ids are weaker than they look.** BUS-UCLM has 683 images for 38 patients, so an image split leaks
   heavily [6]. One benchmark paper counted 1,875 "patient ids" for BUS-BRA although the dataset says 1,064
   patients [6]; that conflict is open (see B3).
5. **No active public leaderboard for 2D breast ultrasound diagnosis was found.** Papers with Code now
   redirects to a Hugging Face page [26]. The nearest are the UUSIC25 challenge (2025; breast malignancy AUC of
   the winner 0.837 on a private test set [9]) and the TDSC-ABUS 2023 challenge (3D, 200 volumes, agreement
   needed [10]). The honest comparison is therefore one we build: fixed patient- or group-level folds plus an
   external set no model saw (section F).
6. **Open models** (section D) have all seen BUSI and most have seen BUS-BRA or UDIAT: UltraSam (CC BY-NC-SA),
   USFM (CC BY-NC), OpenUS (CC BY-NC), SAMUS (MIT), UniUSNet (no licence file found), BUVFM (MIT; video).
   Their weights are not independent of the public sets, so they are comparators, not clean external tests.
7. **Cleared products** (section E): Koios DS for Breast (FDA 2019) improved 15 readers from AUC 0.836 to
   0.873 on 900 cases [23]; BU-CAD (FDA 2021) from 0.7786 to 0.8160 (AUC_LROC) on 628 cases [23]. The vendor
   standalone AUC of Koios DS is 0.945 on a 900-lesion set that has been reused across versions [23]. A 2024
   systematic review found no prospective study of deep learning against readers [24].
8. **Open questions for the user** are in [Limits](#limits). Nothing in this file needs a table read.

## A. Public breast ultrasound datasets not yet in `docs/datasets/public/`

Four breast sets are already recorded there (BUSI Kaggle copy, BUS-BRA, BUSI-WHU, BUS-CoT) plus the Chinese
image-report set. Table 1 adds facts I could verify. Table 2 lists the sets that the epic 4 census already
covers, with only the facts I re-checked now.

**Table 1. Breast ultrasound collections found on 2026-12-03 that the epic 4 census does not list.** One row
per collection. "Read" or "record only" says how I checked it (see the head block). Image counts are what
the source states. "Patient ids" says whether the source states patient-level identifiers. Dashes mean the
source does not say. No file of any set was opened.

| Name (source) | Institution, country, year | Images / patients / lesions | Labels | Reference standard | Patient ids | Licence as stated | Access, where | Checked |
|---|---|---|---|---|---|---|---|---|
| **BUS-Large** (KTH Royal Institute of Technology data repository, DOI 10.71775/kth.frfd6-ymw69) | KTH, Sweden, 2026-10 | "more than 21,00" images from 21 public sets [sic] | unified benign/malignant, lesion masks, BI-RADS | inherited from each source | not stated | CC BY 4.0 | open repository page | record only [15] |
| **Curated BUSI** (Zenodo 19047973, DOI 10.5281/zenodo.19047973) | Aumente-Maestro, Diez, Remeseiro (institution not stated in the record), 2026 | subset of BUSI, count not in the record | normal, benign, malignant, masks | as BUSI | none (as BUSI) | CC BY 4.0 | open, Zenodo | record only [5] |
| **BUSI pruned, 629 images** (Zenodo 21128639 and 20538441) | Ortiz de Murua et al., 2026 | 629 images, masks | binary lesion masks | as BUSI | none | CC BY 4.0 | open, Zenodo | record only [16] |
| **Breast and Lymph Node US** (figshare 30112000) | Taichung Veterans General Hospital, Taiwan, 2025-2026 | 100 public images; about 3,800 annotation files (Labelme JSON); full image set under a DUA | lesion boxes or outlines, metadata | not stated | not stated | CC BY 4.0 (record); full set needs the DUA | figshare; full set controlled | record only [16] |
| **ABUS dataset** (Science Data Bank, DOI 10.57760/sciencedb.j00104.00122) | Pengiran Mohamad, Mashohor, Rahmat (institution and country not stated in the record), 2026-09 | count not in the record | benign or malignant folders with histology subtypes, radiologist outlines, masked images | histology (by folder names) | not stated | CC BY-NC-SA 4.0 | open record | record only [16] |
| **AIBUS demo set** (Zenodo 20904906, DOI 10.5281/zenodo.20904906) | multicentre rural screening study, China (inferred from the title), 2026-06/11 | 871 videos (120 full, 600 training clips, 151 validation clips) and 500 frames with 539 boxes | 3 BI-RADS-based risk classes (1-2, 3, 4A-5); lesion boxes (YOLO) | BI-RADS risk level, not biopsy | not stated | CC BY 4.0 | open, Zenodo | record only [16] |
| **US3M** (Kaggle `timesxy/multimodal-breast-ultrasound-dataset-us3m`) | 2nd Affiliated Hospital of Harbin Medical University, China, 2024 | 1,532 images from 248 patients | benign (0) or malignant (1) per folder; multimodal | not stated | folder per case; 248 patients | CC BY-NC 4.0 | open, Kaggle (free login) | read the Kaggle description [16] |
| **HiSBreast** (Mendeley `5c723rpwz2`, v2 2024-08-15) | Ca Mau General Hospital, Vietnam (Can Tho Univ.) | 972 samples | image, Vietnamese tumour description and diagnosis text; patient codes in JSON | doctor's diagnosis (not stated as biopsy) | patient codes in JSON (not checked) | CC BY 4.0 | open; 1.0 GB zip | read the Mendeley record [16] |
| **Breast cancer ultrasound and pathology 512** (Mendeley `rb4b9x7b67`) | Xinxiang Medical Univ., China, 2025-04 | "512 cases" in one 48 kB CSV (no images in the record) | table only | pathology (title) | not stated | CC BY 4.0 | open | read the record; **no images, not a training set** [16] |
| **Breast-Cancer-Ultrasound-image-2025** (IEEE DataPort, DOI 10.21227/436j-4m39) | BUSI plus a private set from Beijing Friendship Hospital | not stated | 3-class and 4-class (benign, IDC, DCIS, normal) | specialist labels | not stated | CC BY 4.0 | IEEE DataPort | record only; **contains BUSI** [16] |
| **Automation-bias study set** (Science Data Bank, DOI 10.57760/sciencedb.0113w) | 3 tertiary hospitals, China, 2021-2023 | 295 images, one per case | BI-RADS 3-5 lesions; reading records of 148 readers | core needle biopsy or surgery (record text) | one image per case | CC BY-NC-ND 4.0 | open record | record only [16] |
| **BUS-CoT** (already recorded) | several Chinese hospitals and institutes (author list); 5 device types | 11,439 images, 11,850 lesions, 4,838 patients | 99 WHO histopathology classes, BI-RADS, report text, chain-of-thought text | histopathology | patient count stated; split by lesion | CC BY 4.0 (data); article CC BY-NC-ND | figshare | read paper [14] |

**Table 2. Sets the epic 4 census already lists, with the facts I re-checked on 2026-12-03.** Facts not
re-checked are left to the census note. "Not recorded" means no file in `docs/datasets/public/`.

| Name | What I verified now | Not re-checked here (see the census) | Source |
|---|---|---|---|
| **BrEaST** (TCIA Breast-Lesions-USG, DOI 10.7937/9WKK-Q141) | 256 patients; patient-, image- and tumour-level labels; every case confirmed by follow-up or core needle biopsy; BI-RADS category and descriptors; 33 histological diagnoses; scanners Hitachi ARIETTA 70, Esaote 6150, Samsung RS85, Philips Affiniti 70 G and EPIQ 5 G; CC BY 4.0; 2019-2022 Poland. Not recorded. | size 66.67 MB | [12] |
| **UDIAT, "Dataset B"** (Yap et al.) | 163 images (53 malignant, 110 benign) from a second scanner type; access by licence agreement from an institutional e-mail, up to 10 working days; the page names no scanner. Not recorded. | patients, scanner model (epic 4 note says Siemens, "unverified") | [13] |
| **BUS-BRA** (already recorded) | National Cancer Institute, Rio de Janeiro, 4 scanners; 722 benign and 342 malignant cases; senior ultrasonographer BI-RADS 2-5 and outlines; 5- and 10-fold lists supplied; copyright PEB/COPPE-UFRJ. | whether folds are by patient (unverified, see B3) | [11] |
| **NYU Breast Ultrasound Dataset** | **Private**: 288,767 exams, 143,203 patients, 2012-2019; the report says so itself. Not usable. | - | [18] |
| **BUS-UCLM**, **BUS-UC**, **BUSIS**, **OASBUD**, **QAMEBI (BUID)**, **STU-Hospital**, **GDPH&SYSUCC**, **BUSV (CVA-Net)**, **TDSC-ABUS 2023**, **Mendeley sets** | not re-checked; BUS-UCLM's 38 patients for 683 images and its mixed-label patient ids were confirmed through [6]. TDSC-ABUS: 200 volumes, Harbin Medical University Cancer Hospital, agreement by e-mail [10]. | everything else is the epic 4 note's | [6], [10] |
| **HMSS, BUV / Miccai-BUV** | **Not found** under these names in two searches. The video sets found are UVBLS200 (200 videos, release not confirmed), CVA-Net BUSV (188 videos, 113 malignant, 75 benign) and a 572-video set (no download found) | - | search summaries only (unverified) |

## B. Known data problems of the common sets

**B1. BUSI duplicates, mislabels and non-breast images.**

- The letter of Pawlowska, Karwat and Zolek (Data in Brief 48:109247, 2023) compared all image pairs with a
  geometric match, then checked the images by eye [1]. It found: 155 images that copy another (19% of 780);
  70 axilla images (28 benign, 15 malignant, 27 normal; 8% of the set); at least 7 images with a biopsy needle;
  8 images in both the benign and malignant groups and 2 in both benign and normal; at least 19 images with a questionable label (2%). "At most 529 images" remain (399
  without on-image annotations). The masks of duplicated images often disagree.
- Their per-image list is public as a CSV and PDF on Mendeley (DOI 10.17632/k8t3gnx9h6.1, CC BY 4.0) [2].
  A later preprint counts the same list as 346 images in 153 duplicate groups [17]; the two counts are
  different views (images that are copies against images in groups) and I did not reconcile them.
- Curated versions exist: the Curated BUSI set and its method (automated duplicate search plus manual review)
  [5], a 629-image set [16], and the list above. None is an official erratum of the authors; I found none.

**B2. Marks that can act as shortcuts.**

- In BUSI, 126 text, 16 overlay, 127 measurement, 11 Doppler and 15 pictogram annotations were counted [1].
  Measurement marks point at the tumour, so a model can read them. The epic 4 note adds crosshair marks in
  TN5000 and hand-written marks in DDTI and TN3K (not re-checked here).
- BrEaST removed device text by cropping and kept only images without markers, pictograms or text [12].
  Whether BUS-BRA, BUS-UCLM or BUS-CoT left marks is **unverified**.
- **I found no paper that measures how much a model gains from these marks on breast sets.** A cheap test is
  to train on a mark-only crop; this is a suggestion, not a finding.

**B3. Patient leakage and images of one lesion across splits.**

- BUSI has no patient id, so a patient-level split is impossible without the duplicate list [1][3].
  In 1,000 random class-stratified 70/15/15 splits, on average 32.5% of BUSI test images (37 of 115) and
  14.7% of BUSI-WHU test images had a duplicate or a same-patient image in training [3]. A community Kaggle
  note (unreviewed) gives 37.6% for random 80/20 splits [17].
- Effect on scores: Dice of a residual-encoder U-Net in 5-fold cross-validation was 0.7514 on full BUSI and
  0.7144, 0.7179 and 0.7211 after three ways of removing duplicates [4]. The unreviewed Kaggle note reports
  accuracy gains of 4.9 to 18.1 points from image-level folds with frozen features [17] (my reading of an
  author-run table; not independently checked).
- A paper that says its splits follow "the patient-level principle" still used an "image-level random 8:2
  split for BUSI" [20]. So the claim "patient-level" cannot be taken from an abstract.
- BUS-UCLM: 683 images from only 38 patients, and the only set in one benchmark where patient ids carried both
  benign and malignant labels [6]. An image split there leaks almost surely.
- BUS-BRA: Zenodo and the Medical Physics abstract say 1,064 patients for 1,875 images [11]. A 2026
  benchmark that used the set's identifier column reported 1,875 unique ids [6]. Either the column holds an
  image id and not a patient id, or the paper miscounted. **Unresolved.** It matters because the published
  5- and 10-fold lists may then not be by patient. Checking needs the set's own case table, which is a table
  read that needs the user's ok (see Limits).
- BUSI-WHU: 927 lesions from 816 patients [29][3]; groups by patient are possible.
- BUS-CoT: 11,850 lesions from 4,838 patients, and the paper split "at the lesion level" [14]: images of one
  patient with two lesions can still be in train and test.
- The 2026 patient-grouped study of intraductal papilloma (a private cohort, 553 images from 250 patients)
  is titled "image-level splitting inflates apparent performance" [30]; I read only its record, not the
  numbers.

**B4. Re-uploads and mixtures (de-duplication against our own data).**

- BUSI: the Kaggle copy in our records (aryashah2k, 204,421,470 bytes) is one of at least six Kaggle
  uploads with the same byte size and different licences (CC0, Unknown, GNU Free Documentation 1.3, MIT) [16].
  The community note counts 25 Kaggle re-hosts with licences from Unknown to Apache 2.0, and an augmented
  copy (9,016 files) in which 30% of validation images are augmentations of a training duplicate [17].
  IEEE DataPort "Breast-Cancer-Ultrasound-image-2025" embeds BUSI [16].
- Mixtures: BUS-Large merges 21 public sets [15]. UltraSam's US-43d, UniUSNet's BroadUS-9.7K and SAMUS's
  US30K contain BUSI, UDIAT and BUS-BRA among others [22]. BUS-CoT "aggregates data from diverse sources"
  (supplementary section 1 not read) [14]. Any of these can bring a public image into our data under a new
  name. Perceptual-hash matching against the BUSI mapping list is the cheap check.
- Kaggle `orvile` copies of BUS-BRA, BUS-UCLM, BUS-UC and BUSI-WHU are re-uploads (BUS-BRA copy 266,481,594
  bytes against 133,917,740 bytes on Zenodo) [16].

## C. Benchmarks and leaderboards

**Table 3. Public challenges and benchmarks for breast ultrasound found on 2026-12-03.** "Top result" is
what the source reports; ranks are not independent when the test data are private.

| Name, year | Task | Data | Metric | Top result | Notes | Source |
|---|---|---|---|---|---|---|
| **UUSIC25** (Universal UltraSound Image Challenge, MICCAI 2025) | 5 segmentation tasks (breast, cardiac, fetal head, kidney, thyroid) and binary and breast-subtype classification, one model for all | training 11,644 images from 12 sources (9 public sets including BUSI, BUSIS, BUS-BRA for breast; 3 partner hospitals); private test 2,479 images with one unseen centre (NKI, n = 512) | Dice, AUC | winner SMART: macro Dice 0.854 (95% CI 0.848-0.861), macro AUC 0.766; breast malignancy AUC 0.837; breast molecular subtype AUC 0.571 inside and 0.508 at the unseen centre; 15 valid algorithms, 74 teams | the test set is private, so it is not a benchmark we can run | [9] |
| **TDSC-ABUS 2023** (MICCAI 2023) | 3D tumour detection, segmentation and classification | 200 ABUS volumes, Harbin Medical University Cancer Hospital; 17 qualified submissions | Dice, HD, accuracy, AUC, FROC | I did not read the ranking table | 3D, agreement by e-mail; out of scope for 2D | [10] |
| **BreastMNIST** (MedMNIST v2, 2023) | binary classification, normal+benign against malignant, 28 x 28 pixels | 780 BUSI images, random 7:1:2 image split (546/78/156) | AUC, accuracy | ResNet-18 at 28 px: AUC 0.901, accuracy 0.863; ResNet-50 at 224 px: 0.866 and 0.842 | inherits all BUSI problems (B1, B3) | [8] |
| **MedSegBench** (2024) | segmentation, 35 sets | Zenodo record 13359660, CC BY-NC 4.0 | Dice | not read | I could not confirm any breast ultrasound set in it (unverified) | [27] |
| **Papers with Code** tables for BUSI and BUS-BRA | - | - | - | **gone**: `paperswithcode.com` redirects (HTTP 302) to a Hugging Face page | no usable leaderboard | [26] |
| **BUS-BRA lists** | classification and segmentation | 5- and 10-fold lists shipped with the set | any | no table of results read | the folds' patient grouping is unverified (B3) | [11] |

**Split protocols and representative results.** I read the splits in each paper. Rows marked "inflated" use
random image splits on a set with duplicates.

**Table 4. Representative published results on BUSI, BUS-BRA and UDIAT.** The first column says whether the
split is safe for comparison. All values are as reported by the source; none was re-run.

| Set | Model, task | Metric and value | Split | Safe to compare? | Source |
|---|---|---|---|---|---|
| BUSI | ensemble of DeiT and ViT, 2-class | accuracy 96.92%, AUC 97.10%; 3-class accuracy 94.27%, AUC 94.81% | stratified 80/20 image split, no duplicate removal | **no, inflated** | [7] |
| BUSI | same model, trained on BUSI, tested on BrEaST, BUS-BRA, BUSI-WHU | AUC 88.07%, 85.90%, 86.99% | external sets, full test sets | yes, as external check (the model trained on a leaky split) | [7] |
| BUSI | residual-encoder U-Net, segmentation | 5-fold Dice 0.7514 (full), 0.7144 / 0.7179 / 0.7211 (three deduplicated versions) | 5-fold, duplicates handled in 3 ways | yes for the deduplicated rows | [4] |
| BUSI | EfficientNet-B4 multi-task net, segmentation | IoU 72.9%; BUSI-WHU 85.4% | duplicate groups (and patients for BUSI-WHU) kept in one partition; released partition files | yes | [3] |
| BUSI | OpenUS VMamba-S, 3-class | accuracy 87.8% (SD 0.4), F1 86.3% | not stated in the README; BUSI is in OpenUS's data list | **unverified** | [22] |
| BUSI | ResNet-18 at 28 px, binary | AUC 0.901, accuracy 0.863 | random 7:1:2 image split | **no, inflated** | [8] |
| BUS-BRA | OpenUS VMamba-S, segmentation | Dice 91.0% (SD 0.9), IoU 83.5% | not stated; BUS-BRA is in OpenUS's data list | **unverified** | [22] |
| BUS-BRA, BUSI, BrEaST, BUS-UCLM | ResNet-like CNN and ViT, benign against malignant | mean AUROC 0.801 inside the set, 0.719 across sets; best transfer BUS-BRA to BUSI with lesion crops: AUROC 0.905 (ViT), 0.896 (CNN); worst: BUS-UCLM to BUSI whole image 0.513 | patient-id groups (see B3 caveat); no duplicate screening | yes, best available public cross-set table | [6] |
| UDIAT | multi-task model trained on BrEaST, segmentation | Dice 0.81 against 0.59 for the baseline | external test; BrEaST trained 85/15 | yes, clean external use | [21] |
| UDIAT | TransUNet trained on BUSI (zero-shot), segmentation | Dice 75.77, HD95 25.34 (UNet 64.53, UNet++ 52.42) | BUSI split was an image-level random 8:2 | training split leaky; the UDIAT test is external | [20] |
| UDIAT | not recorded: **there is no standard split** (163 images, one centre) | - | - | use it only as an external test | [13] |

Reading: the in-set numbers for classification (AUC 0.95 and above) fall to about 0.72 to 0.88 on another
centre. The external AUROC range 0.51 to 0.91 in [6] depends more on the training set and on cropping than on
the model.

## D. Open-weight models that could run on our images on a local machine

All can run on machine01 or the GPU box with no data leaving it ([DEC-024](../decisions/DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md), the rule that plain data never
leaves machine01). I did not download any weight. Licence is read from the repository's licence file or the
hub card (GitHub API on 2026-12-03). [DEC-143](../decisions/DEC-143-public-sets-no-licence-usable.md) (public sets with no stated licence are usable) says nothing about
weights; whether it covers them is the user's call.

**Table 5. Open ultrasound and breast ultrasound models, 2026-12-03.** "Has seen" is what the repository or
paper lists as training or pre-training data; for the held-out test sets I say so.

| Model | Task | Licence | Weights (as the repository gives them) | Trained on, so has seen | Input, size | Source |
|---|---|---|---|---|---|---|
| **UltraSam** (Strasbourg, 2024, revised 2025) | prompted segmentation (point or box); classification head | CC BY-NC-SA 4.0 (`LICENSE` file) | `UltraSam.pth` on the authors' server | US-43d: 43 public sets, over 282,000 images with masks, including BrEaST, BUID, BUS-UC, BUS-UCLM, BUS-BRA, UDIAT, BUSI; BUS-BRA's official test split was held out for its tests | image plus a prompt; SAM-based | [22] |
| **USFM** (Fudan, MedIA 2024) | self-supervised backbone; fine-tune for segmentation or classification | CC BY-NC 4.0 (`LICENSE`) | `USFM_latest.pth`, Google Drive link in the README | over 2 million images, multi-organ; which public breast sets: not listed in what I read (unverified) | image; ViT backbone | [22] |
| **OpenUS** (2025) | self-supervised backbone; classification and segmentation heads | CC BY-NC 4.0 (README badge) | "pre-trained weights are now available" (link not read) | its data list (README) includes BUSI and BUS-BRA; downstream tests on BUSI and BUS-BRA | image; VMamba-S | [22] |
| **SAMUS** (2023) | prompted segmentation | MIT | trained SAMUS on Google Drive | US30K: TN3K, DDTI, TG3K, BUSI, UDIAT, CAMUS, HMC-QU | 256 x 256 image plus a prompt; SAM ViT-B | [22] |
| **UniUSNet** (BIBM 2024) | breast and other US classification and segmentation, promptable | no licence file found (GitHub shows none) | release page v1.0.0 and BaiduYun | BroadUS-9.7K: ten public sets including BUSI, BUSIS, UDIAT, BUS-BRA | image; Swin-Tiny | [22] |
| **BUVFM** (SCU-MILAB, 2026; institution not stated in what I read) | breast US video BI-RADS risk grading; frame screening with YOLO | MIT (hub card) | Hugging Face `xenosscu/BUVFM`, about 20.9 GB in all | 423K frames, 84K video sequences (own screening data) | video clips | [22][16] |
| **MedSAM** | prompted segmentation, medical images | Apache-2.0 | public | many modalities; ultrasound share and breast sets not checked | box prompt | [22] |
| Small BUSI classifiers on Hugging Face | benign or malignant on BUSI | mixed (Apache-2.0, MIT, AGPL-3.0) | HF model hubs | BUSI only; **not useful as external comparators** | image | [22] |

None of these is a breast-malignancy classifier trained on a patient-grouped, deduplicated, externally
tested protocol. For a clean test, the prompt-based models (UltraSam, SAMUS) fit segmentation of our lesions
best; none gives a validated BI-RADS or malignancy score on still images. I found no BiomedCLIP or EchoCLIP
fit for breast diagnosis; I did not check BiomedCLIP's licence.

## E. Cleared products for breast ultrasound diagnosis

**Table 6. Cleared breast ultrasound software with published performance, from FDA 510(k) summaries read on
2026-12-03 (sponsor-written; not peer reviewed).** AUC values are those the summaries print. "Reference" is
the ground truth the summary states.

| Product (applicant), clearance | Cleared use | Reader study | Standalone | Reference standard | Source |
|---|---|---|---|---|---|
| **Koios DS for Breast** (Koios Medical), K190442, 2019-07-03 | CADx adjunct: sorts a user-chosen lesion region into 4 BI-RADS-aligned classes and reports shape and orientation | 15 readers, 900 cases, two sessions with a 1-month washout; mean AUC rise 0.0370 (0.030 to 0.044); unaided AUC 0.836 to 0.873 aided | AUC 88.2% on 900 lesions from 900 patients not used in training | pathology, or 1-year follow-up if not biopsied | [23] |
| **Koios DS** (breast and thyroid), K212616 (2021), K242130 (2024-11-15, version 3.6), K253884 (2026-07-02, version 3.8) | same, with thyroid added | breast reader study not repeated in the K242130 text I read | breast AUC 94.5%, sensitivity 0.976 (0.960 to 0.992), specificity 0.632 (0.588 to 0.676) on the same 900 lesions (an expanded 1,014 set for drift) | pathology or 1-year follow-up | [23] |
| **BU-CAD** (Taihao Medical), K210670, 2021-12-21 | assists reading of breast ultrasound; BI-RADS descriptors | 16 readers (14 radiologists, 2 breast surgeons), 628 cases (456 US: 189 malignant, 267 benign; 172 Taiwan: 65 malignant, 107 benign); AUC_LROC 0.7786 unaided, 0.8160 aided, rise 0.0374 (0.0190 to 0.0557), p = 0.0001 | AUC_LROC 0.8203 | pathology (197 benign) or 2-year follow-up (177 benign); scanners: GE 451, Philips 100, Canon/Toshiba 72, Acuson 5 | [23] |
| **ClearView cCAD** (ClearView Diagnostics), K161959, 2016-12-28 | shape and orientation descriptors, BI-RADS-based | none in the text I read | accuracy within the 95% CI of three radiologists on 1,204 (shape) and 1,227 (orientation) lesions | consensus of three radiologists, not pathology | [23] |
| **Samsung S-Detect for Breast** | feature of Samsung ultrasound systems | - | - | - | **FDA number not found** (openFDA search for the name found nothing; the hits were X-ray devices); unverified |

Other points:

- openFDA product code POK lists 24 cleared AI items; those for breast ultrasound are Koios (4 entries) [23].
  Sonio Suspect (2025, 2026) is obstetric (not read). I did not search every product code for other breast
  ultrasound AI; ABUS products (for example QVCAD) were not found in openFDA by name.
- The same 900-lesion set was used for the standalone numbers in K190442 and K242130 and K253884 [23], so
  the AUC rise from 0.882 to 0.945 is partly the effect of tuning on one set.
- NYU (not a cleared product): AI AUROC 0.976 on 44,755 test exams; in a reader study AI 0.962 against 0.924
  (SD 0.02) for ten radiologists; false positives down 37.3% with AI assistance [19]. Private data.
- A systematic review of 16 studies (9,238 participants) found **no prospective study** of deep learning
  against readers in clinical workflow and no proof that assistance improved overall reader performance in
  the 12 assistive studies [24].
- **Do not cite** the meta-analysis "Diagnostic accuracy of S-Detect to breast cancer on ultrasonography: A
  meta-analysis (PRISMA)" (Medicine, DOI 10.1097/md.0000000000042740 is its retraction notice, 2025); a
  sister meta-analysis on thyroid has a retraction notice too [25].
- Human baselines on public sets: none verified; the only reader AUCs I read are the two above (0.836, 0.7786
  unaided) and NYU's 0.924.

## F. Leads for epic 9 (nothing decided)

1. **External test sets with a strong reference standard and patient ids.**
   - **BrEaST**: follow-up or core biopsy for all, BI-RADS descriptors, patient-level labels, 5 scanners, CC BY
     4.0, marks removed [12]. Small (256 patients), so wide confidence intervals.
   - **BUS-BRA**: biopsy-proven, 1,064 patients, 4 scanners, BI-RADS [11]. Use it only after the patient-id
     question in B3 is settled.
   - **UDIAT** (163 images): a classic external test for segmentation, but access needs a licence agreement
     and the page states no patient ids [13].
   - **BUS-CoT**: largest and diverse, but only a lesion-level split; deduplicate against other sets first [14].
2. **Extra training data:** BUS-CoT, BUSI-WHU (816 patients, patient groups possible [29]), BUS-UCLM
   (only 38 patients, so low diversity [6]), BUSI after deduplication with the public list [1][2][5].
3. **To avoid, or to use only with a check:** BUSI as a test set (no patient ids, duplicates, axilla images,
   marks); BreastMNIST; any Kaggle or Hugging Face re-upload of BUSI; BUS-Large (a mix that contains BUSI and
   many sets above); IEEE DataPort "2025" (contains BUSI); models that were pre-trained on the very sets we
   would test on (section D).
4. **The most honest "against published results" comparison.** Published AUCs from image-level BUSI splits
   (96 to 97%) are not comparable. A fair way: (a) one fixed set of folds with duplicates grouped by the
   public list and patients grouped where ids exist; (b) a second table with train on one public set, test on
   another (BUS-BRA to BUSI to BrEaST), as the 2026 cross-set benchmark did, where mean AUROC was 0.719 [6];
   (c) report the vendor and reader numbers (Koios 0.836 to 0.873, BU-CAD 0.7786 to 0.8160 on 628 cases)
   only as context, since their sets are private; (d) say plainly that open models were pre-trained on the
   public sets. Reporting the same numbers with the 32.5% leakage figure beside them shows the size of the
   inflation.

## Limits

- **Not re-checked:** BUSV, OASBUD, QAMEBI, STU-Hospital, BUS-UC, GDPH&SYSUCC, BUSIS (dead URL on 2026-11-26) and the
  Mendeley sets rely on the epic 4 note. HMSS and Miccai-BUV could not be found.
- **Record only:** every set in Table 1 except US3M, HiSBreast and Mendeley `rb4b9x7b67` (their descriptions read)
  was read as a DataCite or repository record; papers behind them were not opened.
- **Not read:** the TDSC-ABUS ranking table, the BUS-BRA paper's results and fold rule, USFM's list of
  pre-training sets, UUSIC25's per-team breast Dice, the BUS-CoT supplement (its sources), the full S-Detect
  evidence, the K212616 and K253884 reader-study text.
- **Open question for the user (needs a table read):** are BUS-BRA's case ids patients or images? The
  recorded copy in `docs/datasets/public/bus-bra.md` already holds the case table. One count of distinct
  case ids against the 1,064 patients would settle B3. Per CLAUDE.md the user's ok covers it only if the
  table is on the list for the task.
- **Not independently verified:** the Kaggle community duplicate note (author-run numbers) [17] and the web-search
  summaries marked as such. Several 2026 arXiv or Zenodo items are preprints or unreviewed.
- MDPI, europepmc.org PDFs and FDA PDFs of other years may refuse scripts; I used open-access text only.

## Sources

Each entry: its number within the group, then in bold the number cited in the text. All read on 2026-12-03
unless stated.

1. **[1]** Pawlowska A, Karwat P, Zolek N. Letter to the Editor re: Dataset of breast ultrasound images. Data in Brief 48:109247 (2023). DOI 10.1016/j.dib.2023.109247, PMC10293973. Read full text (PMC open data).
2. **[2]** Pawlowska et al. Supplementary files DIB-D-23-00350, Mendeley Data v1 (CC BY 4.0), DOI 10.17632/k8t3gnx9h6.1. Read the record and file names (a CSV and a PDF).
3. **[3]** Adaptive Bidirectional Task Interaction for Joint Segmentation and Classification of Breast Ultrasound. arXiv 2603.01295, https://arxiv.org/abs/2603.01295. Read the HTML text (leakage figures, BUSI and BUSI-WHU descriptions, Table 2).
4. **[4]** Towards Trustworthy Breast Tumor Segmentation in Ultrasound using Monte Carlo Dropout and Deep Ensembles. arXiv 2508.17768, https://arxiv.org/abs/2508.17768. Read the HTML text (Table 1, deduplication variants).
5. **[5]** Aumente-Maestro C, Diez J, Remeseiro B. A multi-task framework for breast cancer segmentation and classification in ultrasound imaging. Comput Methods Programs Biomed 260:108540 (2025). DOI 10.1016/j.cmpb.2024.108540. Read the abstract (Europe PMC). Dataset: Curated BUSI, Zenodo DOI 10.5281/zenodo.19047973 (DataCite record).
6. **[6]** Wang L. Breast Ultrasound AI Under Dataset Shift: A Patient-Leakage-Aware Benchmark. Diagnostics 16(10):1537 (2026). DOI 10.3390/diagnostics16101537. Read the full PDF (open repository https://opinvisindi.is/items/436637f1-2eb8-4bbe-8064-afc136105896).
7. **[7]** An Interpretable Ensemble Transformer Framework for Breast Cancer Detection in Ultrasound Images. Diagnostics 16(4):622 (2026). DOI 10.3390/diagnostics16040622, PMC12939200. Read abstract and Section 3.3 (open-access text).
8. **[8]** Yang J et al. MedMNIST v2. Sci Data 10:41 (2023). DOI 10.1038/s41597-022-01721-8, PMC9852451. Read the text and Table of baselines.
9. **[9]** Diagnostic Performance of Universal-Learning Ultrasound AI Across Multiple Organs and Tasks: the UUSIC25 Challenge. arXiv 2512.17279 v2, https://arxiv.org/abs/2512.17279. Read the HTML text.
10. **[10]** Tumor Detection, Segmentation and Classification Challenge on Automated 3D Breast Ultrasound: The TDSC-ABUS Challenge. arXiv 2501.15588, https://arxiv.org/abs/2501.15588. Read the dataset and participation sections; challenge page https://tdsc-abus2023.grand-challenge.org/ (not opened).
11. **[11]** Gomez-Flores W, Gregorio-Calas MJ, Coelho de Albuquerque Pereira W. BUS-BRA. Med Phys 51:3110-3123 (2024). DOI 10.1002/mp.16812 (abstract read via Europe PMC); Zenodo record DOI 10.5281/zenodo.8231412 (API read); code README https://github.com/wgomezf/BUS-BRA (read).
12. **[12]** Pawlowska A et al. Curated benchmark dataset for ultrasound based breast lesion analysis. Sci Data 11:148 (2024). DOI 10.1038/s41597-024-02984-z, PMC10830496. Read the text.
13. **[13]** Yap MH et al. Automated Breast Ultrasound Lesions Detection Using CNNs. IEEE JBHI 22(4):1218-1226 (2018). DOI 10.1109/JBHI.2017.2731873 (abstract read); access page https://helward.mmu.ac.uk/STAFF/M.Yap/dataset.php (read).
14. **[14]** A Chain-of-thought Reasoning Breast Ultrasound Dataset Covering All Histopathology Categories. Sci Data 13:370 (2026). DOI 10.1038/s41597-026-06702-9, PMC12988125. Read the text. Data DOI 10.6084/m9.figshare.30838715.
15. **[15]** Yang Z. BUS-Large. KTH data repository, DOI 10.71775/kth.frfd6-ymw69 (DataCite record only; no paper found).
16. **[16]** Repository records: DataCite listing for "breast ultrasound" datasets (137 records, fetched 2026-12-03): Zenodo 20904906 (AIBUS demo), 21128639 and 20538441 (BUSI pruned), figshare 30112000 (Taichung), Science Data Bank sciencedb.j00104.00122 (ABUS) and sciencedb.0113w (automation bias), IEEE DataPort 10.21227/436j-4m39; Mendeley API records 5c723rpwz2 (HiSBreast) and rb4b9x7b67; Kaggle API lists and records (US3M, HiSBreast, BUSI uploads, `orvile` copies); HF model hub `xenosscu/BUVFM` (card and file list).
17. **[17]** Das Gupta R. BUSI Breast Ultrasound: Duplicate Groups and Folds. Kaggle dataset, https://www.kaggle.com/datasets/rajandasguptaml/busi-breast-ultrasound-duplicate-groups-and-folds (2026-11-29). Read the description. **Community upload, unreviewed.**
18. **[18]** Shamout F et al. The NYU Breast Ultrasound Dataset v1.0 (report, 2021). https://cs.nyu.edu/~kgeras/reports/ultrasound_datav1.0.pdf. Read the abstract and Section 1.
19. **[19]** Shen Y et al. Artificial intelligence system reduces false-positive findings in the interpretation of breast ultrasound exams. Nat Commun 12:5645 (2021). DOI 10.1038/s41467-021-26023-2, PMC8463596. Read the abstract.
20. **[20]** UltraSeg (GPU-free ultrasound segmentation). arXiv 2606.15176, https://arxiv.org/abs/2606.15176. Read the HTML text (split description, Table 3).
21. **[21]** Multi-task, BI-RADS-informed breast ultrasound segmentation with external validation (trained on BrEaST; tested on UDIAT, BUSI, BUS-UCLM). arXiv 2511.15968, https://arxiv.org/abs/2511.15968. Read the HTML text (title not recorded in my notes).
22. **[22]** Model repositories (GitHub API and README/LICENSE, read 2026-12-03): openmedlab/USFM (CC BY-NC 4.0; paper Jiao J et al., Med Image Anal 96:103202, DOI 10.1016/j.media.2024.103202, abstract read), CAMMA-public/UltraSam (CC BY-NC-SA 4.0; arXiv 2411.16222 v2 read), xianlin7/SAMUS (MIT), Zehui-Lin/UniUSNet, XZheng0427/OpenUS (arXiv 2511.11510 not opened), SCU-MILAB/AIBUS-CODE (BUVFM), bowang-lab/MedSAM (Apache-2.0).
23. **[23]** FDA: openFDA 510(k) API `api.fda.gov/device/510k.json` (product code POK, names Koios, BU-CAD, cCAD); 510(k) summary PDFs read: K190442, K242130 (also K253884 for the 900-case numbers), K210670, K161959 at `accessdata.fda.gov/cdrh_docs/pdf19`, `pdf24`, `pdf21`, `pdf16`. K212616 and the K253884 reader study not read.
24. **[24]** Diagnostic performance of deep learning in ultrasound diagnosis of breast cancer: a systematic review. npj Precis Oncol 2024. DOI 10.1038/s41698-024-00514-z, PMC10821881. Read the abstract.
25. **[25]** Retraction notices: Medicine, DOI 10.1097/md.0000000000042740 (PMC12282726; S-Detect breast meta-analysis) and 10.1097/md.0000000000042738 (PMC12212843; thyroid). Read the Europe PMC records (titles only).
26. **[26]** `https://paperswithcode.com/sota/medical-image-segmentation-on-busi`: HTTP 302 to `https://huggingface.co/papers/trending` on 2026-12-03 (header check).
27. **[27]** MedSegBench, Zenodo record 13359660 (CC BY-NC 4.0; API read; file list shows no breast set) and GitHub zekikus/MedSegBench README (no breast mention found).
28. **[28]** Epic 4 census, breast and thyroid note: [breast_thyroid_datasets.md](epic4-public-ultrasound-datasets-notes/breast_thyroid_datasets.md) (project text, read).
29. **[29]** Statistically Rigorous and Interpretable Radiomics for Benign-Malignant Classification on the BUSI-WHU Breast Ultrasound Dataset. J Imaging Inform Med 2026. DOI 10.1007/s10278-026-02295-2. Read the abstract (927 lesions, 816 patients).
30. **[30]** Gundogdu S et al. Image-level splitting inflates apparent performance through repeated patient-level variables in breast ultrasound AI (intraductal papilloma). Zenodo record DOI 10.5281/zenodo.24054295 (DataCite description only; paper not read).
