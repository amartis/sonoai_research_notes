# 2026-12-01

Current status: [epic 4 status page](../../epics/epic4-public-ultrasound-datasets.md). This note is a dated log and is not kept up to date.

Round 4 of the search for public ultrasound datasets missing from the census of epic 4 (public
ultrasound datasets, [DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md),
the epic 4 mission). The census is the 271-row dataset list of the
[stage 1 study](../../literature/epic4-public-ultrasound-datasets-study.md). Earlier rounds: the
[first log](2026-12-01-epic4-census-gap-search-claude.md) (rounds 1 and 2, web search summaries) and the
[round 3 log](2026-12-01-epic4-census-gap-search-round3-claude.md) (metadata records read on four hosts).
Written by Claude (Fable 5.2) at the user's request. Not a decision and not part of the census.
Public dataset names only; no project data.

**Trust level.** As in round 3: licence, file count, size and description come from the public
metadata record of each dataset, read through the host's own interface on 2026-12-01. No dataset
file was downloaded and no image was opened. A description is the uploader's claim.

## Done

- Mendeley Data: all 41 result pages for "ultrasound" (405 datasets) plus 10 pages for two related
  queries, 449 distinct records; the records of 18 hits were read.
- figshare: 9 more queries, 202 distinct records; 5 records read.
- Harvard Dataverse search (300 records, which includes datasets harvested from other Dataverse
  sites), Dryad search (300), PhysioNet topic page (9 entries), OSF project titles (100).
- Each new name was checked by keyword against the stage 1 study, its research notes and
  `docs/datasets/`.
- Still running at the time of writing: 12 targeted Zenodo queries (the service is slow). Their
  results go to the next log.

## Observations

| # | Dataset | Content as the record states | Licence or terms | Files and size |
|---|---|---|---|---|
| 1 | [URI-CAD, kidney](https://doi.org/10.21950/0E0CTF) (2026-05; Hospital Ramón y Cajal, Madrid) | 1,985 images: 450 healthy and 1,535 pathological kidneys; kidney masks, global pathology flags, boxes of local lesions; 2 nephrologists | CC BY-NC 4.0 | 3 files, 2.38 GB |
| 2 | BonUS, bone in ultrasound, 11 parts on Harvard Dataverse, for example [part 1](https://doi.org/10.7910/DVN/SJFFB2) and [the combined part](https://doi.org/10.7910/DVN/0QHL8Y) (2026-02) | bone surface segmentation, several institutions | own data use agreement, files not restricted | 1 zip each; 1.09 GB and 0.54 GB for the two read |
| 3 | [Shoulder measurements set](https://data.mendeley.com/datasets/fmydwr2djt) (2025-12) | shoulder images for glenohumeral subluxation: acromiohumeral distance, supraspinatus tendon and deltoid thickness | CC BY 4.0 | 6,212 files (6,205 images), 1.49 GB |
| 4 | [Tongue in ALS](https://data.mendeley.com/datasets/8d939wvc7r) (2020) | tongue ultrasound and MRI with outlines, 206 patients with amyotrophic lateral sclerosis and 104 controls | CC BY 4.0 | 6 files, 0.20 GB |
| 5 | [3D-EUS-PAF](https://data.mendeley.com/datasets/vy5wv4t3zt) (2026-09) | 160 three-dimensional endoanal images, 34 patients, 7 classes of perianal fistula and abscess | CC BY-NC 4.0 | 2 files, 0.03 GB |
| 6 | [Actinic keratosis, skin](https://data.mendeley.com/datasets/w3x8p3bf42) (2026-04) | 239 high-frequency ultrasound and dermatoscopy images, 78 people | CC BY 4.0 | 478 files, 0.10 GB |
| 7 | [Fetal anal pit](https://data.mendeley.com/datasets/v8b7kpk246) (2025-02) | prenatal images of the perianal muscle complex, 20 to 38 weeks | CC BY 4.0 | 1 zip, 0.23 GB |
| 8 | [COVID-19 dataset](https://data.mendeley.com/datasets/6rs5mnvktk) (2020) | "including ultrasound images"; mix not stated | CC BY 4.0 | 296 images, 0.02 GB |
| 9 | [Bladder cancer detection](https://doi.org/10.6084/m9.figshare.28505048.v1) (2025-02) | data of a bladder cancer model; whether it holds images is not stated | CC BY 4.0 | 1 file, 0.04 GB |
| 10 | [Diaphragm in 4D](https://doi.org/10.17866/rd.salford.29290757.v2) (2026-06) | volume recordings of diaphragm motion, 12 participants, with code | CC BY-NC-SA 4.0 | 82 files, 6.50 GB |
| 11 | [Cattle ovaries](https://doi.org/10.7910/DVN/YC9KAX) (2025-06) | ovary and corpus luteum images with label files | CC0 | 423 files (211 images), 0.05 GB |
| 12 | [Mouse tumour raw signal volumes](https://data.mendeley.com/datasets/w3cmdx9sc3) (2026-08) | 227 cross-sections of tumours in 29 mice, radio-frequency data | CC BY 4.0 | 1 zip, 0.10 GB |

Table 1. New candidates of round 4, not found in the census, with metadata records read on
2026-12-01. Row 1 adds kidney disease labels, which the census has only for stones.

| # | Lead | Content as the record states | Why it is only a lead |
|---|---|---|---|
| 1 | Emergency lung and bowel annotations, Harvard Dataverse: [lung, 741 patients](https://doi.org/10.7910/DVN/HFTV7D) and [small bowel obstruction, 490 patients](https://doi.org/10.7910/DVN/VEBLGF) (2026-10) | labels for 6,654 lung clips and 3,931 abdominal clips | one spreadsheet each; the clips need a data use agreement by contact |
| 2 | [Lung videos, bacterial pneumonia](https://doi.org/10.6084/m9.figshare.35140000.v1) (2026-11) | reference labels of 110 videos | labels only; the description is cut where it speaks of the original videos |
| 3 | [UteroMap](https://osf.io/8m2d4/) (2026-03) | uterus measurements of 814 women | records; no sign of images |
| 4 | [Maternal fat measurement](https://physionet.org/content/maternal-ultrasound-nutrition/1.0.0/) and [visceral fat in pregnancy](https://physionet.org/content/maternal-visceral-adipose/1.0.0/) | measurements from ultrasound | pages not read; may hold no images |
| 5 | [Navigated bronchoscopy ultrasound with PET](https://doi.org/10.5061/dryad.6t1g1jx78) (2025), [spine imaging with a large array](https://doi.org/10.5061/dryad.9zw3r22sx) (2025) | feasibility data | records not read |

Table 2. Leads of round 4 that hold labels or measurements only, or were not read.

Found and set aside:

- Already in the census: the hip dysplasia set of TOBB ETU Hospital (CC BY-NC-ND 4.0 and written
  consent of the publisher needed), the thyroid cancer set with cell images, the brachial plexus
  set with 227 patient videos (the Dataverse record gives 41,000 annotated frames, CC BY-NC-SA 4.0,
  0.61 GB), the knee cohort set, two skin layer sets, a re-split of the fetal head set.
- No images: an endometriosis record and an intrauterine lesion record (one spreadsheet each), the
  obstetric blind sweep record (one spreadsheet), a hidradenitis record (two figures), a breast
  descriptor record (tables), a heart attack echo record and a soleus muscle record (under 0.01 GB).
- Not medical images of people or animals: phantom and material testing sets, a chicken fillet bone
  fragment set.

Method notes: the Harvard Dataverse search also returns records harvested from other Dataverse
sites (Spain, Canada), which is how the Madrid kidney set appeared. An OSF search by project title
returns mostly review protocols.

## Next

1. Round 5: the pending Zenodo queries; other Dataverse sites; hosts not yet queried.
2. Add the confirmed sets of the round 3 log and of Table 1 to the census in research round 2 of the
   stage 1 study, with licences judged under
   [DEC-143](../../decisions/DEC-143-public-sets-no-licence-usable.md) (sets with no licence stated
   are usable; stated licences still bind). Several rows here are non-commercial, which the open
   point on commercial use of [DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md)
   point 4 decides.
