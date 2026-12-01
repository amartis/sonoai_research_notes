# 2026-12-01

Current status: [epic 4 status page](../../epics/epic4-public-ultrasound-datasets.md). This note is a dated log and is not kept up to date.

Round 5, the last of this session, of the search for public ultrasound datasets missing from the
census of epic 4 (public ultrasound datasets,
[DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md), the epic 4 mission).
The census is the 271-row dataset list of the
[stage 1 study](../../literature/epic4-public-ultrasound-datasets-study.md). Earlier logs of the same
day: [rounds 1 and 2](2026-12-01-epic4-census-gap-search-claude.md) (web search summaries),
[round 3](2026-12-01-epic4-census-gap-search-round3-claude.md) and
[round 4](2026-12-01-epic4-census-gap-search-round4-claude.md) (metadata records read).
Written by Claude (Fable 5.2) at the user's request. Not a decision and not part of the census.
Public dataset names only; no project data.

**Trust level.** As in rounds 3 and 4: licence, size and description come from the public metadata
record (the host's own record, or the DataCite record of the dataset's DOI), read on 2026-12-01.
No dataset file was downloaded and no image was opened. A description is the uploader's claim.

## Done

- OpenAlex (an open index of scholarly works): all papers with an ultrasound word in the title in
  the journals Scientific Data (30) and Data in Brief (35), and 400 works since 2024-06 titled
  "ultrasound dataset".
- DataCite (the registry of dataset DOIs): the 2,500 newest dataset DOIs with an ultrasound word in
  the title, which covers university and national repositories that the earlier rounds did not query.
- Zenodo: 12 targeted queries, 357 distinct records.
- The records of 40 new hits were read. Each name was checked by keyword against the stage 1 study,
  its research notes and `docs/datasets/`.

## Observations

| # | Dataset | Content as the record states | Licence or terms | Files and size |
|---|---|---|---|---|
| 1 | [Cesarean scar defect set](https://zenodo.org/records/17789273) (2026-03; paper doi:10.1038/s41597-026-08213-z) | transvaginal images with masks; the record says the paper was accepted on 2026-08-25 | CC BY 4.0 | 1 file, 0.02 GB; was a lead in the first log, now open |
| 2 | [REBRO, micro-ultrasound prostate](https://zenodo.org/records/19347646) (2026-03) | prostate segmentation, with a split | CC BY 4.0 | 1 file, 12.93 GB |
| 3 | [MRI and ultrasound prostate, Stanford](https://doi.org/10.57761/kpkb-m438) (2026-07) | MRI and transrectal ultrasound with prostate and pathology-confirmed cancer labels | CC BY-NC-ND 4.0 | 3,288 files, 19.08 GB; host needs an account, access terms not read |
| 4 | [Expert-annotated kidney set, EAKUID](https://zenodo.org/records/18918817) and [kidney set, UKUID](https://doi.org/10.5281/zenodo.18918138) (2026-03; Semnan, Iran) | kidney images, a subset with expert annotation | CC BY 4.0 | 94 files, 0.05 GB for the first; second not read |
| 5 | [FOCUS-7D](https://doi.org/10.5281/zenodo.21806451) (2026-08) | multi-organ; the newly public part holds 6,432 images (heart, fetal head, kidney and a challenge subset) | CC BY 4.0 | file list not read |
| 6 | [BUS-Large](https://doi.org/10.71775/kth.kxrjk-gq496) (2026-10) | breast, harmonised from existing public sets, with masks and clinical labels | CC BY 4.0 | size not stated; a merge, so duplicates of census sets |
| 7 | [Automated breast ultrasound set](https://doi.org/10.57760/sciencedb.j00104.00122) (2026-09) | benign and malignant cases by pathology type, whole-breast volumes | CC BY-NC-SA 4.0 | 1 file, 1.93 GB |
| 8 | [Breast set for an automation bias study](https://doi.org/10.57760/sciencedb.0113w) (2026-09) | 295 images from 3 hospitals in China, pathology as reference, reader decisions | CC BY-NC-ND 4.0 | 297 files, 0.07 GB |
| 9 | [Ovarian tumours, B-mode and contrast, v2](https://doi.org/10.21227/6r9p-5x34) (2026-04) | 324 image groups, lesion outlines | CC BY 4.0 | size not stated; this is the unlocated row 18 of the first log |
| 10 | [Carpal tunnel benchmark](https://doi.org/10.21227/bh8s-m916) and [transoesophageal echo set](https://doi.org/10.21227/aj3n-pf63) (2026) | no detail; heart videos in standard views from one Beijing hospital | CC BY 4.0 | IEEE DataPort; download terms not read |
| 11 | [Lung A-line and B-line set](https://zenodo.org/records/15582542) (2025-06) | frames for A-line and B-line classification, with code | MIT | 1 file, 1.16 GB |
| 12 | [Forearm set for hand gestures](https://zenodo.org/records/21825018) (2026-08) | forearm recordings with finger joint angles | CC BY 4.0 | 6 files, 77.49 GB |
| 13 | [Shoulder 3D set](https://zenodo.org/records/20283247) (2026-05) | 321 volumes, 5 healthy volunteers, humerus masks | CC BY 4.0 | 1 file, 8.50 GB |
| 14 | [Biceps tendon junction videos](https://zenodo.org/records/7081639) (2022) | muscle-tendon junction at varied elbow angles | CC BY 4.0 | 2 files, 27.34 GB |
| 15 | [Microvascular cancer detection](https://zenodo.org/records/10684867) (2024) | acoustic angiography volumes acquired in vivo (species not stated) | CC BY 4.0 | 1 file, 14.59 GB |
| 16 | [Abdominal ultrasound tomography example](https://doi.org/10.6084/m9.figshare.31043818.v2) (2026-01) | one healthy volunteer, whole cross-section | CC BY 4.0 | 2 files, 15.03 GB |

Table 1. New candidates of round 5, not found in the census, with records read on 2026-12-01.

| # | Lead | Content as the record states | Why it is only a lead |
|---|---|---|---|
| 1 | [Prenatal blind sweeps by novices](https://doi.org/10.34973/e0ar-fq78) (2026-04, Radboud University) | 942 files, 113 GB, with maternal and fetal data | closed access |
| 2 | [Transcranial set, MSN-TCSeg](https://zenodo.org/records/22065614) (2026-08) | midbrain and substantia nigra masks | on request, CC BY-NC 4.0 |
| 3 | [Radial vessels set](https://zenodo.org/records/20055711) (2026-05) | no description | restricted |
| 4 | Papers with a dataset but no host found: a liver steatosis and fibrosis set labelled by FibroScan (doi:10.1007/s00261-025-05309-9), a breast video set (doi:10.1016/j.eswa.2026.132141), an eye front-segment measurement set (doi:10.1167/tvst.15.8.19) | as the titles state | data pages not found or empty |
| 5 | Data papers not in the census and not read: prostate motion by transperineal ultrasound (doi:10.1038/s41597-022-01583-0), ankle muscle ultrafast images (doi:10.1038/s41597-024-04285-x), two reconstruction sets (doi:10.1016/j.dib.2025.112083, doi:10.1016/j.dib.2025.112001) | as the titles state | records not read |

Table 2. Leads of round 5.

Found and set aside:

- A converted bundle of 13 public sets (6.4 GB, Karlsruhe), all sources already in the census.
- Tables or reports only: a radial artery blood pressure set (features of 90 patients), a newborn
  brain scoring record, a heart duct record, a cow teat measurement record, a single-patient breast
  lymphoma record, model weights for two liver and thyroid papers, a Kaggle thrombus record with an
  empty description.
- FOCUS-7D and the second kidney record could not be read on Zenodo (the request timed out); their
  rows above use the DataCite record.

Totals of the session, over all four logs, after removing rows that turned out to hold no images or
to be in the census: about 55 datasets with open files that the census lacks, and about 25 leads
(restricted, on request, or host not found). New disease areas with open files: stomach cancer,
endometriosis, cesarean scar defect, carpal tunnel, lung tumours, kidney disease beyond stones,
perianal fistula, biliary atresia, uterine disorders, shoulder, tongue in ALS, actinic keratosis,
diaphragm, optic nerve.

Method notes: DataCite and OpenAlex found more than the search engine did, and at lower cost. A
Zenodo record number in a DOI can be a "concept" number that redirects to the latest version.
Kaggle and IEEE DataPort were not queried directly (Kaggle needs a credential; IEEE DataPort has no
open search interface), so both stay under-covered.

## Next

1. Add the confirmed rows of the four logs to the census in research round 2 of the stage 1 study,
   one row each, with the licence judged under
   [DEC-143](../../decisions/DEC-143-public-sets-no-licence-usable.md) (sets with no licence stated
   are usable; stated licences still bind).
2. Decide which of them join the downloads of
   [DEC-142](../../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md) (disease-label
   sets in the common box public folder); the Madrid kidney set of the round 4 log and the gastric,
   biliary and liver-adjacent rows are the closest to the labels of dataset 261023. This needs the user.
3. Open points that change the list: commercial use (many rows are non-commercial) and the Kaggle
   credential, both under [DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) point 4.
