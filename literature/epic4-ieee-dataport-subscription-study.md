# What an IEEE DataPort subscription would add for epic 4 and epic 5 ([TASK-447](../../backlog/tasks/task-447%20-%20Epic-4-study-what-an-IEEE-DataPort-subscription-would-add-subscription-only-ultrasound-sets-their-labels-sizes-and-licences-and-the-liver-and-diagnosis-content-of-the-Union-Hospital-report-set-epic-5-hepatitis-test-request.md))

- Date: 2026-12-09. Written by Claude (Sonnet 5.5, agent infra-t447-ieee-dataport) for TASK-447 (epic 4
  study of an IEEE DataPort subscription). Epic 4 is the public ultrasound datasets epic
  ([DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md), its mission); epic 5 is the
  liver hepatitis epic ([DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md) is listed in the
  task as its mission; not re-read here).
- Why: on 2026-12-09 epic 5 asked epic 4 for a public test benchmark of liver B-mode images with a
  hepatitis or no-hepatitis indication (about 250 to 300 positives and at least as many negatives). One lead
  is the Union Hospital Wuhan report set (DOI 10.21227/g85n-vd10) behind a subscription. The user wants to
  know what paying would give before deciding. The earlier source search for epic 5 is in the
  [2026-12-02 hepatitis journal note](../journal/2026/2026-12-02-hepatitis-ultrasound-public-search-claude.md)
  (Table 2 row 5, Section 9 third entry). The epic 4 census
  ([stage 1 study](epic4-public-ultrasound-datasets-study.md)) did not search IEEE DataPort (its Section 2
  gap list says so).
- Rules kept: read-only public pages; no login, no subscription, no payment, no data file downloaded, no image
  opened, no report text read. Every number is marked V (verified: URL and read date given) or U (unverified).
  Nothing is decided here.

## 1. Method

1. **DOI list.** IEEE DataPort DOIs all start with the prefix 10.21227. The DataCite API
   ([api.datacite.org/dois?prefix=10.21227](https://api.datacite.org/dois?prefix=10.21227), read 2026-12-09)
   reports 26,511 DOIs under that prefix (V). I ran 31 word queries (ultrasound, ultrasonography, sonography,
   echocardiography, B-mode, Doppler, elastography, liver, hepatitis, fatty liver, cirrhosis, breast, thyroid,
   fetal, kidney, carotid, lung, ovarian, prostate, gallbladder, and others) over titles and descriptions and 37
   title-word queries (hepat*, abdom*, muscle, tendon, nerve, tumor, lesion, medical image, and others). That
   gave about 515 DOIs from the first run and about 280 new ones from the second. I read all titles and
   screened descriptions with a word filter for ultrasound terms.
2. **Pages.** For every clinical or animal image candidate (about 70 DOIs after merging versions) I read the
   public HTML page of the dataset on ieee-dataport.org (read 2026-12-09, no login): access type ("Subscription
   Required" box or the open-access path), listed files with sizes, and the licence. The Union Hospital page,
   the subscription page and two keyword pages were read the same way.
3. **Copies elsewhere.** The epic 4 census notes in
   [epic4-public-ultrasound-datasets-notes/](epic4-public-ultrasound-datasets-notes/), and 5 web searches.
4. **Limits (U).** (a) DataCite word search sees only sets whose title or description holds a searched word;
   a set described with other words is missed, so the list below is a lower bound, not the full census.
   (b) Seven pages answered HTTP 403 to a plain request (a repeat after a pause gave 403 again; five of them are in Table 1); I did not
   try to get around that. They are marked "page blocked". (c) The pages show file sizes, but the file
   list is shown only in part and never the image counts; image counts come from the DataCite abstract text
   and are marked as such. (d) "Subscription" here means the page's box "This dataset requires an IEEE
   DataPort Subscription" (the site calls these "Standard Datasets"). Open Access datasets live under the
   `/open-access/` path and need a free login (census, [hosts note](epic4-public-ultrasound-datasets-notes/hosts_access_and_terms.md)).
   (e) The search did not use the site's own search page, only keyword pages ("ultrasound" 7 sets,
   "ultrasound imaging" 5 sets listed; V), which agree with the DataCite finding.

## 2. What the subscription is (V, [ieee-dataport.org/subscribe](https://ieee-dataport.org/subscribe), read 2026-12-09)

- Individual plan: 40 USD a month. It gives view, download and cloud access for all datasets, including
  non-Open Access ones; 2 TB storage per dataset for own uploads; free standard uploads; a DOI per
  dataset; competition entry. The page states no download quota and no terms of use beyond a link to
  IEEE's site terms; it says dataset owners keep copyright.
- IEEE Society members get the individual subscription free by logging in.
- Files can be read from S3 with AWS keys that come with a subscription (census
  [hosts note](epic4-public-ultrasound-datasets-notes/hosts_access_and_terms.md), section "IEEE DataPort").
  So one month is enough to copy files; whether the subscription may be stopped after one month without a fee
  is not stated on the page (U).

## 3. Question 1: ultrasound image sets on IEEE DataPort

Counted: sets of ultrasound images or video of living or ex vivo tissue (human or animal), by DOI with
versions merged. Left out: RF or channel-data sets for beamforming (about 25 DOIs: plane-wave, CUBDL, PICMUS,
Field II, carotid single plane wave and similar), phantom-only sets (gelatin phantom video frames,
breast phantom), signal or sensor sets (ultrasonic non-destructive testing, radar, lidar), and tabular
sets. Section 3.2 lists the sets that matter for this task.

**Table 1. IEEE DataPort ultrasound image sets found by organ and access type (distinct sets; V for the
access type, page read 2026-12-09).** "Blocked" is a page that answered HTTP 403. "Derived" is a set that
reuses images of an open source (so adds nothing new). Phantom, RF and tabular sets are not counted.

| Organ | Subscription (read) | Open Access (read) | Page blocked (not read) | Derived or organ not stated (subscription) |
|---|---|---|---|---|
| Liver | 2 (C2U; Union Hospital report set, which also holds thyroid and breast) | 0 | 0 | 0 |
| Thyroid | 2 (34-image DDTI subset; TNUS, no file listed) | 0 | 1 (ThyroidMTD) | 0 |
| Breast | 1 (BUSI plus a private hospital part) | 0 | 0 | 4 (RefLSM, PELDA U-Net, Point, Image Speaks) |
| Ovary and uterus | 1 (ovarian tumours v2) | 0 | 1 (ovarian tumours v1) | 1 (DBSAM, uterus HIFU part) |
| Fetal | 1 (HC18 copy) | 0 | 0 | 0 |
| Heart (echo, TEE) | 3 (CAMEO, mitral regurgitation Doppler, TEE) | 0 | 0 | 2 (EchoNet-Dynamic derived time series; synthetic echo images) |
| Vessels (Doppler, TCD) | 2 (radial artery, EECP; neither lists a file) | 0 | 0 | TCD database: many DOIs, not re-read (row V9 of the [heart, lung and vessels census note](epic4-public-ultrasound-datasets-notes/heart_lung_vessels_datasets.md) calls it free account) |
| Brain, spine (animal) | 2 (porcine brain with cotton balls; porcine spinal cord, 2 DOIs) | 0 | 0 | 0 |
| Muscle, tendon, bone, nerve | 3 (fascicle/Hough, neck video, acupuncture video) | 0 | 3 (neck muscle segmentation, muscle-tendon junction, carpal tunnel) | 1 (knee bone models from US) |
| Kidney | 1 (rat kidney, localization-microscopy demo, 0.9 MB, not a kidney image set) | 0 | 0 | 0 |
| Other animal | 0 | 1 (mouse embryo, 3D high-frequency US) | 0 | 0 |
| **Total** | **18** | **1** | **5** | **8+** |

Reading the table: of the 24 counted sets (read or blocked), 18 need a subscription,
1 is Open Access and 5 could not be read; I found no gallbladder, human kidney, prostate, lung or
fetal-plane set at all (the "lung", "prostate" and "kidney" queries returned none that is ultrasound
images; U because of limit 4a). TCD (transcranial Doppler) versions are not counted because I did not
re-read them. Only one set is in the liver row besides Union Hospital.

### 3.1 Per-set entries that matter (each row V unless marked U)

**Table 2. The IEEE DataPort ultrasound sets with human clinical images, read on 2026-12-09.** Size is the
file size shown on the page. Images are from the DataCite abstract unless marked. Licence is the DataCite
rights field of each set (CC BY 4.0 for every row, read from each DataCite record 2026-12-09). "Copy elsewhere" is from the epic 4 census or my web searches.

| DOI suffix | Set | Organ | Access | File size (page) | Images, labels | Copy elsewhere |
|---|---|---|---|---|---|---|
| g85n-vd10 | Ultrasonic report data (Union Hospital) | thyroid, breast, liver | Subscription | data hidden; one 13.5 kB document shown | 9,695 images, 4,109 exams, Chinese reports | none found (section 4) |
| s2xg-mk22 | C2U | liver (US and CT) | Subscription | 90.01 MB | liver and lesion masks on US and CT; image count not stated (U); reports | none found |
| 436j-4m39 | Breast-Cancer-Ultrasound-image-2025 | breast | Subscription | 623.51 MB | BUSI (benign, malignant, normal; masks) plus a private Beijing hospital part; count of the private part not stated (U) | BUSI part is open ([breast and thyroid census note](epic4-public-ultrasound-datasets-notes/breast_thyroid_datasets.md)) |
| sngn-4j95 | Abnormal thyroid ultrasound images | thyroid | Subscription | 1.1 MB | 34 images, subset of DDTI | DDTI on Kaggle (row T20 of the [breast and thyroid census note](epic4-public-ultrasound-datasets-notes/breast_thyroid_datasets.md)) |
| 9t0p-b108 | Thyroid Nodule Ultrasound (TNUS) | thyroid | Subscription | no file listed on the page | 4,376 images with puncture boxes and 2,626 with masks (web search summary of the page, U) | none found |
| j19a-g428 | ThyroidMTD | thyroid | page blocked | not read | 1,088 nodules, 938 patients, pathology-confirmed labels (DataCite text) | none found |
| 6r9p-5x34 | Multi-modal ultrasound for ovarian tumours v2 | ovary | Subscription | 189.45 MB | 324 examination bags (each a set of B-mode and contrast-enhanced images of one tumour), 293 patients, histology labels | MMOTU is open (row 33 of the [fetal and gynaecology census note](epic4-public-ultrasound-datasets-notes/fetal_obgyn_datasets.md)) |
| fqws-9g10 | Automated measurement of fetal head circumference (HC18) | fetal | Subscription | 57.83 MB | 1,334 images | Zenodo, open (row 1 of the [fetal census note](epic4-public-ultrasound-datasets-notes/fetal_obgyn_datasets.md)) |
| kvaz-eh57 | CAMEO | heart (9 views) | Subscription | 7.43 GB | image count not stated | none found; row H27 of the [heart, lung and vessels census note](epic4-public-ultrasound-datasets-notes/heart_lung_vessels_datasets.md) already lists it as paid |
| 69k1-hz81 | Mitral regurgitant ultrasound images | heart (color Doppler) | Subscription | 967.9 MB | 1,035 images, patients with MR | none found |
| aj3n-pf63 | Transesophageal echocardiography dataset | heart (TEE) | Subscription | 318.76 MB | count not stated | none found |
| 7mkz-3831 | medical processing | Doppler images for conception prediction | Subscription | 1.48 GB | count and labels not stated (U) | none found |

Animal or ex vivo sets (not for the human benchmarks): porcine brain with retained cotton balls (v4y4-k985,
525.29 MB, 860 images by web search summary U, no copy found), porcine spinal cord (33h3-qx42 and a spelling
twin j4jq-av25, 10,223 B-mode images, 2 files 213.89 MB and 1.02 GB; the census lists a Google Drive copy,
[other anatomy note](epic4-public-ultrasound-datasets-notes/other_anatomy_and_general_datasets.md)), mouse
embryo 3D high-frequency US (drmd-xq36, Open Access, 1.94 GB, CC BY 4.0).

A DataCite hit that is not ultrasound: "Liver lesion segmentation" (6ec4-0m16, Subscription, 105.51 MB, more
than ten thousand liver images, more than four thousand lesions). The abstract names no modality; its paper
("Boundary-sensitive segmentation of small liver lesions", IEEE J Biomed Health Inform, 2024) is a liver
lesion method; I could not confirm the modality and did not count it (U; it is probably CT).

## 4. Question 2 and 3: the Union Hospital report set

**Table 3. Facts on the Union Hospital set, DOI 10.21227/g85n-vd10 (title "Ultrasonic report data").** Source
for all V rows: the dataset page [ieee-dataport.org/documents/ultrasonic-report-data](https://ieee-dataport.org/documents/ultrasonic-report-data)
and its DataCite record, read 2026-12-09.

| Question | Answer | Status |
|---|---|---|
| Access | "Subscription Required"; login by SAML; page says it is for subscribers including IEEE Society members | V |
| What the subscription unlocks, file list | The file list is shown on the page without login, and it holds one file only: "Dataset.docx", 13.5 kB. The user saw the same list on 2026-12-09. No image file is listed, and 9,695 images cannot fit in 13.5 kB. So the subscription unlocks that document only; the images are either not on IEEE DataPort or reached through a link or a request route named inside the document (which of these is unknown until the document is read) | V (list), U (what the document says) |
| Content (abstract) | Retrospective routine-care ultrasound examinations at Union Hospital, Tongji Medical College, Huazhong University of Science and Technology, 2025 to 2026; thyroid, mammary and liver; 4,109 examination-level image-report pairs; 2 to 5 images per exam; 9,695 images (mean 2.36 per exam); one finalized Chinese report per exam | V |
| Liver share | Not stated anywhere. If the three organs were equal, about 1,370 liver exams (my arithmetic, a pure assumption) | U |
| Are diagnoses stated | The abstract says "finalized diagnostic reports", so each exam has a report; no label file, no diagnosis classes, no mention of hepatitis, fatty liver or cirrhosis. Whether a report names hepatitis can only be seen by reading report text after payment | U |
| Image type | Not stated (B-mode or also Doppler); "ultrasound images" only | U |
| Licence | CC BY 4.0 (DataCite rights field, SPDX cc-by-4.0) | V |
| Download terms | No terms on the page beyond the subscription; owners keep copyright (subscribe page) | V |
| Dates | Page created and last updated 2026-07-30 (DataCite: 2026-07-30); the page shows 164 views (read from the page; DataCite viewCount is 0) | V |
| Authors | Citation author Jie Yang; submitted by Puxiang Lai; no institution, e-mail or paper listed | V |
| Paper | None found. 4 web searches for the set, the 4,109 and 9,695 counts and the submitter gave no paper; two 2026 arXiv papers on multi-image ultrasound report generation (2610.11610, 2607.01908) do not mention the set (their abstract pages read 2026-12-09) | U (negative result) |
| Public sample | None. The only free file is the 13.5 kB document (its text was not read) | V |
| Data offered without subscription | Not found. No second host (Zenodo, figshare, Kaggle, GitHub) found in 4 searches; the page names no contact route except the submitter's name. Asking the submitter is the only route and the user's decision | U (negative result) |

Cost note: a one-month subscription costs 40 USD (V). It is zero if a team member is an IEEE Society member
(V, subscribe page); ask the team.

## 5. What it means for epic 5 hepatitis

- The Union set has reports, not hepatitis labels. A hepatitis indication would have to come from the report
  text (for example a conclusion naming chronic hepatitis or diffuse liver disease). Ultrasound reports in
  routine care mostly describe echotexture, not a serology-based hepatitis diagnosis (my reading of the
  [epic 5 label-ambiguity study](epic5-liver-disease-continuum-label-ambiguity-study.md), not re-checked
  here), so a clean hepatitis label is not expected.
- Rough size, all assumptions (U): liver exams about 1,370 (one third of 4,109); a report that names
  hepatitis or chronic hepatitis in 1 to 5 % of them gives about 14 to 70 exams, which is well under the
  250 to 300 positives epic 5 asked for. I give no better estimate because the liver share and the report
  wording are not visible.
- C2U (liver US and CT with reports, 90 MB) is about focal liver lesions, not hepatitis (abstract V; labels U).
- No other IEEE DataPort liver ultrasound set was found (Table 1). Liver tabular sets (chronic liver disease
  laboratory values, 51 patients; no images) are not images.

## 6. Verdict: one month of subscription (40 USD)

**Table 4. What one month would add, by organ.** "Useful" means human clinical B-mode or Doppler images with
labels that are not already open elsewhere. Counts are the page's or abstract's; "?" means not stated.

| Organ | Useful sets added | Images added (stated) | Comment |
|---|---|---|---|
| Liver | 2 (C2U, Union liver part) | ? (C2U), up to about 1,370 exams in Union (U) | lesion masks (C2U), reports (Union); hepatitis not labelled |
| Thyroid | 2 or 3 (ThyroidMTD if the page opens, TNUS if files exist, Union thyroid part) | 1,088 nodules (ThyroidMTD, V); TNUS 4,376 + 2,626 (U) | TNUS lists no file, so it may be empty (U) |
| Breast | 1 to 2 (private part of the Beijing set, Union mammary part) | ? | BUSI part is already open |
| Ovary | 1 (v2) | 324 examinations (V) | v2 is a larger version of v1 |
| Heart | 3 (CAMEO, mitral regurgitation, TEE) | 1,035 (mitral, V); others ? | Doppler and TEE are outside the scope of epic 1 (upper-abdomen anatomy segmentation) and epic 3 (spotting liver diseases) |
| Fetal, kidney, gallbladder | 0 | 0 | HC18 is already open on Zenodo; no human kidney or gallbladder set |
| Total | about 7 to 9 distinct sets (the Union set counted once, though it appears in 3 organ rows) | not summable: most counts are not stated | |

1. **Hepatitis positives for epic 5: expect few, probably 0 to about 70 exams, not 250 to 300.** Confidence
   low: the liver share, the report wording and the existence of a hepatitis label are all invisible before payment.
2. **What payment buys with certainty:** access to about 7 to 9 distinct sets, mostly small, none with hepatitis
   labels; the larger value is the Union report set (9,695 images, thyroid, breast, liver).
3. **Cheaper first step:** write to the submitter (name on the page) and ask for the liver share and whether
   a diagnosis field exists; or ask whether any team member has an IEEE Society membership (free access).
4. **My recommendation:** do not pay for hepatitis positives alone. Pay only if the user also wants the
   thyroid, breast and ovary report data or labels, and then plan one month: copy the files through the S3 keys
   in the first days, and treat the content as private until the storage rule is clear (below).
5. **Open policy question for the user:** the rule for public ultrasound sets ([DEC-179](../decisions/DEC-179-epic4-public-ultrasound-sets-storage-rule.md), storage of openly
   published sets) speaks of openly published data; a CC BY set behind a subscription with patient reports may
   need its own decision before it goes into the common box or S3.

How sure: the access types, sizes and licences are read from the pages (V). The image counts, the liver share
and everything about hepatitis are not visible, so points 1 and 2 are estimates (U).

## 7. Sources (all read 2026-12-09)

- Union page and DataCite record: https://ieee-dataport.org/documents/ultrasonic-report-data ; https://api.datacite.org/dois/10.21227/g85n-vd10
- Subscription page: https://ieee-dataport.org/subscribe
- Keyword pages: https://ieee-dataport.org/keywords/ultrasound ; https://ieee-dataport.org/keywords/ultrasound-imaging
- Liver lesion segmentation: https://ieee-dataport.org/node/11754
- Dataset pages in Table 2 under https://ieee-dataport.org/documents/ (slugs from the DataCite record of each DOI)
- Two arXiv abstract pages: https://arxiv.org/abs/2610.11610 ; https://arxiv.org/abs/2607.01908
- Epic 4 census notes: [epic4-public-ultrasound-datasets-notes/](epic4-public-ultrasound-datasets-notes/)
