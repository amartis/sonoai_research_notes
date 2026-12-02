# 2026-12-02

Current status: [epic 4 status page](../../epics/epic4-public-ultrasound-datasets.md). This note is a dated log and is not kept up to date.

Round 6 of the search for public ultrasound datasets missing from the census of epic 4 (public
ultrasound datasets, [DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md),
the epic 4 mission). The census is the 271-row dataset list of the
[stage 1 study](../../literature/epic4-public-ultrasound-datasets-study.md). Earlier logs:
[rounds 1 and 2](2026-12-01-epic4-census-gap-search-claude.md),
[round 3](2026-12-01-epic4-census-gap-search-round3-claude.md),
[round 4](2026-12-01-epic4-census-gap-search-round4-claude.md) and
[round 5](2026-12-01-epic4-census-gap-search-round5-claude.md).
Written by Claude (Fable 5.2) at the user's request. Not a decision and not part of the census.
Public dataset names only; no project data.

**Trust level.** Licence, size and description come from the public metadata record (the host's own
record, or the DataCite record of the dataset's DOI; DataCite is the registry of dataset DOIs), read
on 2026-12-01 and 2026-12-02. No dataset file was downloaded and no image was opened. A description
is the uploader's claim. IEEE DataPort records give no size, and a download there needs a free account.

## Done

- DataCite, by repository: all DOIs with an ultrasound word in the title for 20 repository
  prefixes, among them IEEE DataPort (130), Science Data Bank (67), Kaggle (8), PhysioNet (22),
  4TU.ResearchData (102), the Madrid, Canadian, Dutch, Stuttgart, Strathclyde and University College
  London repositories, Synapse and The Cancer Imaging Archive.
- DataCite, by wording: the 1,000 newest datasets titled with sonography, echocardiography,
  elastography and similar words but not "ultrasound", and the 99 datasets whose description (not
  title) speaks of ultrasound images with labels.
- The records of 59 hits were read. Each name was checked by keyword against the stage 1 study, its
  research notes and `docs/datasets/`.

## Observations

| # | Dataset | Content as the record states | Labels | Licence | Files and size |
|---|---|---|---|---|---|
| 1 | [Liver haemangioma and hepatocellular carcinoma](https://doi.org/10.6084/m9.figshare.30759050.v1) (2025-12) | 5,466 B-mode images in two classes, grouped by patient, with a metadata sheet | class | CC BY 4.0 | 0.82 GB |
| 2 | [Biliary atresia and other cholestatic diseases of infants](https://doi.org/10.6084/m9.figshare.27274026.v5) (2025-07) | 2,759 images of 1,019 infants (377 with biliary atresia, 642 without), 183 images of named abnormal signs, blood values | class | CC BY 4.0 | 5 files, 0.50 GB |
| 3 | [Thy-Wise thyroid nodules](https://doi.org/10.6084/m9.figshare.20417895.v1) (2022; Jinan University) | nodule images, benign or malignant by pathology, one folder per nodule | class | CC BY 4.0 | 1 file, 3.40 GB |
| 4 | [Thyroid nodule set TNUS](https://doi.org/10.21227/9t0p-b108) (2025-03) | 4,376 images with puncture position marks and 2,626 images with thyroid and nodule masks | segmentation, detection | CC BY 4.0 | IEEE DataPort |
| 5 | [Rheumatic heart disease screening](https://doi.org/10.21950/YTIUVA) (2026-10) | heart videos in 5 views of 154 schoolgirls in Sierra Leone, findings by 2 cardiologists, classes under 7 screening guidelines; 13 studies with a suspicious finding | class | CC0 | DICOM files; total not summed |
| 6 | [Mitral regurgitation images](https://doi.org/10.21227/69k1-hz81) (2025-05; Dehradun, India) | 1,035 colour Doppler images in 3 views, all of patients with the disease | class (one disease) | CC BY 4.0 | IEEE DataPort |
| 7 | [Union Hospital report pairs](https://doi.org/10.21227/g85n-vd10) (2026-07) | 9,695 images in 4,109 examinations of thyroid, breast and liver, each with a Chinese report | reports | CC BY 4.0 | IEEE DataPort; row 16 of the first log, now read |
| 8 | [C2U](https://doi.org/10.21227/s2xg-mk22) (2025-09) | liver CT and ultrasound images with reports; liver and lesion outlines | segmentation, reports | CC BY 4.0 | IEEE DataPort |
| 9 | [Breast cancer images 2025](https://doi.org/10.21227/436j-4m39) (2025-12) | a copy of the public BUSI set plus a set of Beijing Friendship Hospital in 3 classes and in 4 classes (benign, invasive ductal carcinoma, ductal carcinoma in situ, normal), 65 marked images | class | CC BY 4.0 | IEEE DataPort |
| 10 | [PCOSClassify](https://doi.org/10.6084/m9.figshare.27600816.v1) (2024-11) | ovary images for polycystic ovary syndrome classification | class | CC BY 4.0, "research and education only" | 0.17 GB |
| 11 | [3MOT-US](https://doi.org/10.6084/m9.figshare.32983205.v1) (2026-07) | 66,419 images of 7 organs with text reports, merged from 22 public sets | reports, class | CC BY 4.0 | 1 file, 6.64 GB; a merge, so mostly duplicates of census sets |
| 12 | [Neck muscle set](https://doi.org/10.21227/85vx-qr65) (2019) | 1,100 labelled images of the back neck muscles of 28 healthy adults, plus an MRI and ultrasound set of 25 adults | segmentation | CC BY | IEEE DataPort |
| 13 | [Pig spinal cord set](https://doi.org/10.21227/33h3-qx42) (2024-06) | 10,223 images of 25 pig spinal cords before and after injury | segmentation, detection | CC BY 4.0 | IEEE DataPort; in the census only as a source of a merged set |
| 14 | [Brain foreign body set](https://doi.org/10.21227/v4y4-k985) (2025-01) | 860 annotated images of pig brains outside the body with cotton balls | detection | CC BY 4.0 | IEEE DataPort |
| 15 | [Mouse embryo set](https://doi.org/10.21227/drmd-xq36) (2021) | 3D high-frequency volumes with manual labels | segmentation, class | CC BY 4.0 | IEEE DataPort |
| 16 | [Robotic scanning cases, MEIRUS](https://zenodo.org/records/18752615) (2026-02) | videos of 7 organs (carotid, thyroid, liver, gallbladder, pancreas, spleen, kidney) with model-made organ overlays and robot data | none by hand | CC BY 4.0 | 3 files, 6.32 GB |
| 17 | [Kidney images, USIK](https://zenodo.org/records/18655056) (2026-02; Semnan, Iran) | kidney images of 47 patients | not stated | CC BY 4.0 | 97 files, 0.06 GB; sister record of the kidney sets of the round 5 log |
| 18 | [Left kidney scanning demonstrations](https://doi.org/10.21227/yyv3-1323) (2024-06) | 5 examinations of the left kidney for each of 24 volunteers | none | CC BY 4.0 | IEEE DataPort |
| 19 | [Blood flow in aortoiliac stents](https://doi.org/10.4121/c.5615425.v2) (2021) | contrast recordings at high frame rate, duplex images and raw data of patients with stents | none | CC0 | many parts |
| 20 | [Calf muscle set](https://doi.org/10.6084/m9.figshare.26502868.v1) (2024-08) | gastrocnemius recordings of 8 people with force and muscle signals | none | CC BY 4.0 | 118 files, 8.66 GB |
| 21 | Tongue recordings for speech: [AUSpeech](https://doi.org/10.57760/sciencedb.18722) (2024-12) and a [Mandarin multimodal set](https://doi.org/10.57760/sciencedb.j00001.01617) (2026-03) | tongue ultrasound with audio | text | not stated; CC BY-NC-SA 4.0 | 726 GB; 44 GB |
| 22 | [Multi-view heart example](https://doi.org/10.3886/E241296V2) (2026-01) | 30 studies with 3 views each and labels of ventricle abnormality | class | not stated | host needs an account |

Table 1. New candidates of round 6, not found in the census. Rows 1 and 2 are the closest to the
liver and bile duct labels of the project dataset 261023.

| # | Lead | Content as the record states | Why it is only a lead |
|---|---|---|---|
| 1 | [CardioMassTTE-1151](https://zenodo.org/records/21883037) (2026-08) | 1,151 heart images with masks of masses, thrombus against other | restricted |
| 2 | [Ovarian morphology record](https://zenodo.org/records/22259178) (2026-09) | no description | restricted, CC BY-NC-ND 4.0 |
| 3 | [3D thyroid of 57 healthy volunteers](https://doi.org/10.4121/265d24f7-a02f-43bd-9807-aa731dad6431) (2023) | volumes of both lobes | "restrictive licence" |
| 4 | [Pancreas elastography record](https://zenodo.org/records/3517913) (2019) | solid pancreatic lesions | restricted |
| 5 | [Liver nodule record, TUS-Net](https://doi.org/10.57760/sciencedb.33446) (2026-04) | atypical liver cancer among suspicious nodules, three ultrasound modes | 2 files, 0.02 GB, CC BY-ND 4.0; too small to hold the images |
| 6 | Source sets named in the 3MOT-US record and not found in the census by name: Ghost-Gallbladders, US3M, BUSG, BUET-BUSD, Ovarian-Cyst | as named | hosts not looked up yet |

Table 2. Leads of round 6.

Found and set aside:

- Already in the census: the fetal heart set DELTA, the heart view set CAMEO, BCMID, MMOTU, PCOSGen,
  two breast sets on Mendeley Data, the fetal plane set, the transoesophageal quality set and the
  fetal biometry set of University College London, the MIMIC echo family, two liver sets with Kaggle
  DOIs, the liver mass and prostate biopsy sets of The Cancer Imaging Archive.
- Tables or models only: a fatty liver examination sheet of one centre in Guangxi, a heart duct
  record, descriptor sheets for a public breast set, a bone age record, a follicular thyroid model,
  a thigh muscle model, a cardiac database of signals and measurements, a fetal face set of surface
  meshes.
- Not people or animals: phantom sets, a microrobot tracking set. A maternal health record on Zenodo
  is a sample of a paid product.

Method notes: asking DataCite by repository prefix is the only open way found to list IEEE DataPort
and Kaggle. Only Kaggle datasets with a DOI appear (8), so Kaggle stays under-covered.

## Next

1. Round 7: full-text search of open-access papers (Europe PMC) and preprints (arXiv) for dataset
   releases; round 8: code hosts.
2. Add the confirmed rows to the census in research round 2 of the stage 1 study, with licences
   judged under [DEC-143](../../decisions/DEC-143-public-sets-no-licence-usable.md) (sets with no
   licence stated are usable; stated licences still bind).
