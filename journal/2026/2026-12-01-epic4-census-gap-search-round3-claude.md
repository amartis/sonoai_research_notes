# 2026-12-01

Current status: [epic 4 status page](../../epics/epic4-public-ultrasound-datasets.md). This note is a dated log and is not kept up to date.

Round 3 of the search for public ultrasound datasets missing from the census of epic 4 (public
ultrasound datasets, [DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md),
the epic 4 mission). The census is the 271-row dataset list of the
[stage 1 study](../../literature/epic4-public-ultrasound-datasets-study.md). Rounds 1 and 2 are in the
[first log](2026-12-01-epic4-census-gap-search-claude.md) (candidates from web search summaries only).
Written by Claude (Fable 5.2) at the user's request. Not a decision and not part of the census.
Public dataset names only; no project data.

**Trust level.** New in this round: the public metadata record of each dataset was read through the
host's own interface (Zenodo, figshare, Mendeley Data, Hugging Face). "Read" below means licence,
file count, total size and description come from that record on 2026-12-01. No dataset file was
downloaded and no image was opened. A record's description is the uploader's claim, not a check of
the content.

## Done

- Read the metadata records of the round 1 and 2 candidates hosted on the four hosts above.
- Queried the hosts' search interfaces for "ultrasound" datasets (Zenodo newest 100 and best 50,
  figshare 4 queries of 100, Hugging Face names, Mendeley Data 12 pages of 10) and read the records
  of the new hits.
- 10 more web searches (Korea, Japan, Africa, India, Spanish and Portuguese, liver contrast
  ultrasound, breast video, muscle disease, two benchmark papers).
- Each new name was checked by keyword against the stage 1 study, its research notes and
  `docs/datasets/`.

## Observations

| # | Dataset | Content as the record states | Licence | Files and size | Status of the first-log row |
|---|---|---|---|---|---|
| 1 | [Neonatal biliary atresia](https://data.mendeley.com/datasets/pw2w73mg8v/2) | gallbladder region, atresia against not | CC BY 4.0 | 1 zip, 0.01 GB (small) | confirmed open |
| 2 | [UDDMD-2025](https://data.mendeley.com/datasets/jps36d9fn9/2) | uterine disorders, 223 patients, images and reports, Bangladesh | CC BY 4.0 | 1 zip, 0.42 GB | confirmed open |
| 3 | [Diaphragm set](https://data.mendeley.com/datasets/9646jc27n6) | 556 M-mode and 296 B-mode images with masks | CC BY 4.0 | 2,692 files, 0.77 GB | confirmed; the record title is wrong, the content is the diaphragm set |
| 4 | [Transorbital optic nerve](https://data.mendeley.com/datasets/kw8gvp8m8x/2) | optic nerve, multicentre, data and code | CC BY 4.0 | 1 zip, 6.84 GB | confirmed open |
| 5 | [Paired images and reports](https://data.mendeley.com/datasets/jcx53ry56w/1) | 256 studies: 23 breast, 233 "other" | CC BY 4.0 | 262 files, 0.35 GB | confirmed open |
| 6 | [Cervix videos](https://data.mendeley.com/datasets/s27zfxgbpj/1) | 30 pregnancies, long clips and analysed frames | CC BY 4.0 | 2,420 files, 6.80 GB | confirmed open |
| 7 | [Pig ovarian follicles](https://data.mendeley.com/datasets/z6p55dvbxj) | animal ovary | CC BY 4.0 | 867 images, 0.11 GB | confirmed open |
| 8 | [Dairy cow udder](https://data.mendeley.com/datasets/2c3xf92pk4) | 3,072 B-mode images of the mammary gland | CC BY 4.0 | 4 files, 0.82 GB | confirmed open |
| 9 | [Carotid with optoacoustic images](https://zenodo.org/records/17238247) | 10 participants | CC BY 4.0 | 1 file, 0.14 GB | confirmed open |
| 10 | [SonoInstruct](https://huggingface.co/datasets/Ssdaizi/SonoInstruct) | multi-organ images with question-answer pairs; train and test splits | Apache 2.0 | 64 files | confirmed open; image origin still unknown |
| 11 | [Multi-anatomical ultrafast set](https://zenodo.org/records/22936172) | 20,431 raw radio-frequency acquisitions; paper doi:10.1016/j.dib.2026.113259 | CC BY 4.0 | landing page only; data on the authors' university server | confirmed, off-host |
| 12 | [Fine-grained multi-centre set, Quanzhou](https://zenodo.org/records/8367932) | 120,354 images, 38,875 patients | none stated | no files visible | **restricted**: moves to the leads |
| 13 | [TAT-Det](https://zenodo.org/records/21861476), [DentScanNet data](https://zenodo.org/records/20468531) | testicular appendage torsion; periodontal ultrasound | CC BY 4.0 | no files visible | restricted, as logged |
| 14 | [Rotator cuff tear](https://data.mendeley.com/datasets/86yst6346m), [parathyroid localisation](https://data.mendeley.com/datasets/43fx6tx2xv/1) | one spreadsheet each | CC BY-NC 3.0; CC BY 4.0 | 1 xlsx each | **no images: dropped** |
| 15 | [Lateral elbow tendinopathy](https://figshare.com/articles/dataset/Ultrasound_findings_in_lateral_elbow_tendinopathy/16713427) | review of examination findings | CC BY 4.0 | 1 file, under 0.01 GB | **most likely a table: dropped** |
| 16 | [EchoVLM-Thyroid](https://huggingface.co/datasets/chaoyinshe/EchoVLM-Thyroid) | not readable without a login | - | - | gated, unread |

Table 1. Candidates of the first log after their metadata records were read on 2026-12-01. Rows of
the first log on other hosts (PhysioNet, GitHub, project pages, IEEE DataPort, TIB) were not read.

| # | Dataset | Content as the record states | Licence | Files and size |
|---|---|---|---|---|
| 1 | [GastricUS-Seg](https://doi.org/10.6084/m9.figshare.34033485.v1) (2026-09) | 616 transabdominal images after oral contrast, 104 patients with confirmed gastric cancer, lesion masks | CC BY 4.0 | 1 file, 0.18 GB |
| 2 | [Endometriotic lesion benchmark](https://doi.org/10.6084/m9.figshare.31927908.v2) (2026-08) | transvaginal and transrectal images, confirmed endometriosis, lesion masks | CC0 | 3 files, 0.15 GB |
| 3 | [Pulmonary lesion set](https://doi.org/10.6084/m9.figshare.32672274.v1) (2026-06) | 2,756 images of peripheral lung lesions, masks and biopsy labels, 5 folds | CC BY 4.0 | 3 files, 0.83 GB |
| 4 | [BiElast-CTS](https://doi.org/10.6084/m9.figshare.32316171.v1) (2026-05) | carpal tunnel: 147 wrists (78 healthy, 69 confirmed), paired B-mode and elastography, median nerve masks | CC BY 4.0 | 1 file, 0.06 GB |
| 5 | [Breast and axillary lymph node set](https://doi.org/10.6084/m9.figshare.30112000.v2) (2026-04) | 100 public images; annotation files for about 3,800 images whose images are not released | CC BY 4.0 | 4 files, 0.03 GB |
| 6 | [Paired point-of-care and cart-based images](https://doi.org/10.6084/m9.figshare.31889833.v3) (2026-11) | spatially aligned pairs for image enhancement (subject type not seen) | CC BY 4.0 | 5 files, 0.11 GB |
| 7 | [Appendix ultrasound, feature reports](https://doi.org/10.6084/m9.figshare.34783548.v2) (2026-10) | 10,445 feature-level training images plus two test cohorts, as stated | CC BY 4.0 | 8 files; listed size 0.01 GB does not fit, to be checked |
| 8 | [Thyroid nodule analysis](https://doi.org/10.6084/m9.figshare.32146717.v1) (2026-05) | data of a classification and segmentation paper; may be a copy of a known set | CC BY 4.0 | 1 file, 0.47 GB |
| 9 | [Alveolar bone at 40 MHz](https://doi.org/10.6084/m9.figshare.32248623.v1) (2026-05) | raw frames of tooth-supporting bone, with code | CC BY 4.0 | 275 files, 1.30 GB |
| 10 | [Gait set with muscle ultrasound](https://doi.org/10.6084/m9.figshare.28937612.v1) (2026-03) | healthy walking: ultrasound, muscle signals, motion capture | CC BY 4.0 | 4 files, 10.18 GB |
| 11 | Uterine fibroid images, [classification](https://data.mendeley.com/datasets/552zbvzwrk) and [detection](https://data.mendeley.com/datasets/n2zcmcypgb) (2023) | fibroid images; the second with annotation files | CC BY 4.0 | 0.28 GB and 0.30 GB |
| 12 | [Carotid intima-media images, Cyprus](https://zenodo.org/records/23098462) (2026-10) | common carotid artery, the image set of the Loizou papers | CC BY 4.0 | 1 file, 0.01 GB |
| 13 | [Navigated bronchoscopy ultrasound](https://zenodo.org/records/4991954) (2018) | endobronchial ultrasound with navigation, feasibility study | CC0 | 4 files, 1.04 GB |
| 14 | [Photoacoustic and ultrasound set](https://zenodo.org/records/23768761) (2026-10) | 15 volunteers, blood oxygen estimation | CC BY 4.0 | 10 files, 13.90 GB |
| 15 | [Lung set for tuberculosis triage](https://huggingface.co/datasets/AI-POCUS-COP/ultrai-lung-ultrasound) (2026-11) | lung images with labels and splits | data use agreement, manual approval | 13,397 files |
| 16 | [Lung clips benchmark](https://huggingface.co/datasets/bcm-liuzlab/pocus-atlas-bench) | 150 clips taken from The POCUS Atlas (a teaching site already in the census) | CC BY-NC 4.0 | 304 files |
| 17 | [Vein thrombosis DICOM set](https://huggingface.co/datasets/fihsy/DICOM_DVT_ULTRASOUND) | no description | MIT | 4 files |
| 18 | [Temporomandibular joint](https://zenodo.org/records/14760859) (2025) | 142 images, masks of 3 structures | CC BY-NC 4.0 | restricted, no files visible |

Table 2. New candidates of round 3, not found in the census, with metadata records read on
2026-12-01. Rows 1 to 4 are new disease areas with open files.

Found and set aside:

- Already in the census under another name or copy: the Hugging Face copy of the Dhaka abdominal
  organ set (5,005 images, 563 patients), the uterine fibroid video set of the LGRNet paper, the
  FLARE 2025 ultrasound set, the fetal "3 vessels and gallbladder" set.
- Not ultrasound images: a figshare uterine fibroid set of 308 patients treated with focused
  ultrasound holds MRI frames and clinical tables; a Zenodo set on testicular torsion in children
  (111 patients) is one small file of clinical and ultrasound-derived values; a figshare synovitis
  grading record (312 patients, 1,248 images in the study) lists files under 0.01 GB.
- Not public: the liver tumour database of the Japan Society of Ultrasonics in Medicine (94,427
  images, 29,264 cases, as a 2022 study states) and the Indian pregnancy programme with over a
  million images; no public release was found for either.
- Mendeley Data lists 405 datasets for the query "ultrasound"; 120 were read so far. Unread hits
  that look relevant: a 3D endoanal set for perianal fistulas, a hip dysplasia set, obstetric blind
  sweeps, intrauterine lesions, an endometriosis set, a biopsy needle set.

Method notes: the Zenodo search allows 25 records per page without a login and is slow; the
figshare search needs a POST request; a Hugging Face search matches repository names only, so
organ words return mostly unrelated repositories.

## Next

1. Round 4: read the remaining Mendeley Data pages and the unread hits above; more Zenodo pages.
2. The steps of the [first log](2026-12-01-epic4-census-gap-search-claude.md) still hold: confirm
   licences under [DEC-143](../../decisions/DEC-143-public-sets-no-licence-usable.md) (sets with no
   licence stated are usable) and add confirmed sets to the census in research round 2.
