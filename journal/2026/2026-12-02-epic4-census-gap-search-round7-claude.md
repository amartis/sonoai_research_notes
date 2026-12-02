# 2026-12-02

Current status: [epic 4 status page](../../epics/epic4-public-ultrasound-datasets.md). This note is a dated log and is not kept up to date.

Round 7 of the search for public ultrasound datasets missing from the census of epic 4 (public
ultrasound datasets, [DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md),
the epic 4 mission). The census is the 271-row dataset list of the
[stage 1 study](../../literature/epic4-public-ultrasound-datasets-study.md). The previous log is
[round 6](2026-12-02-epic4-census-gap-search-round6-claude.md); it links the earlier ones.
Written by Claude (Fable 5.2) at the user's request. Not a decision and not part of the census.
Public dataset names only; no project data.

**Trust level.** This round started from papers, not from data hosts. Content comes from the
paper's abstract (through Europe PMC, the open index of life-science papers) and, for six
open-access papers, from the data availability statement in the full text. Only where a row gives a
licence and size was the host's metadata record read. No dataset file was downloaded and no image
was opened.

## Done

- Europe PMC: 187 papers of 2017 to 2026 with an ultrasound word and a dataset word in the title.
- OpenAlex (an open index of scholarly works): 225 works since 2019 titled with an ultrasound word
  and "benchmark", "database", "open-access" or "publicly available". The round 5 log covered
  titles with "ultrasound dataset".
- About 70 titles were checked by keyword against the stage 1 study, its research notes and
  `docs/datasets/`. Most were already there. The abstracts of 17 papers and the full text of 6
  were read for the place of the data.
- The arXiv search interface refused the request (HTTP 403), so it was not used.

## Observations

| # | Dataset | Content as the paper or record states | Labels | Access |
|---|---|---|---|---|
| 1 | [Thyroid image database TUD](https://github.com/NEU-LX/TUD-Datebase) (paper doi:10.1016/j.ultrasmedbio.2023.12.011) | thyroid nodule images of one hospital in China, with and without on-screen markers, plus normal thyroid images | segmentation | link to a Chinese cloud drive in the repository; licence not stated |
| 2 | [MRI and transcranial ultrasound registration set](https://osf.io/zdcjb/) (paper doi:10.1002/mp.17666) | brain volumes of 8 healthy people, registered by hand by 3 raters | registration only | OSF, open; licence and size not read |
| 3 | Arm ultrasound in lymphoedema after breast cancer (papers doi:10.1109/tbme.2023.3253646 and doi:10.1109/tuson.2026.3748076) | raw signals of 39 people with masks of skin, fat and muscle by 2 experts; a second set of 57 people with severity grades | segmentation; class | the first paper calls it public; the authors' site was not read |

Table 1. New candidates of round 7 with open or probably open files.

| # | Lead | Content as the paper states | Why it is only a lead |
|---|---|---|---|
| 1 | Endoscopic ultrasound of pancreatic tumours (paper doi:10.1007/s10278-025-01729-7) | 7,825 images of 606 patients; 175 examinations with tumour and masks, 431 without; confirmed by histopathology | host not found |
| 2 | [Heartbeat](https://github.com/BCV-Uniandes/Heartbeat) (paper doi:10.3389/fcvm.2026.1726484) | fetal heart images of 1,475 patients in Colombia with clinical data; congenital heart disease in about 7% | request form that checks the applicant's institution |
| 3 | [Liver 3D ultrasound and CT registration set](https://github.com/Alexbalala/LiverRegNet) (paper doi:10.1016/j.bspc.2025.107597) | paired liver volumes | by e-mail request |
| 4 | Appendix videos for training (paper doi:10.1186/s13089-024-00386-1) | 75 emergency videos of children, normal appendix and appendicitis | on request |
| 5 | Mayo Clinic breast set CADBUSI (paper doi:10.1007/s10278-025-01784-0) | 756,315 images and 136,197 videos of 60,688 patients, pathology labels | the paper says it is not public; only the code is |
| 6 | African Breast Imaging Dataset (preprint doi:10.1101/2025.08.26.25334483) | planned open set of ultrasound, mammograms and pathology | a protocol; no data yet |
| 7 | [Internal mammary artery duplex record](https://zenodo.org/records/10077206) (paper doi:10.1016/j.dib.2023.110004) | women after mastectomy and radiotherapy | record not read; may hold measurements only |

Table 2. Leads of round 7.

Found and set aside, already in the census: the Argentine plaque set, the open lung set of
emergency patients (OpenPOCUS), the cardio-oncology set EchoRisk, the early pregnancy set FUSEP,
the vein thrombosis video set, the spinal surgery ultrasound and CT set, the 3D ovary follicle set,
the retinal detachment video set, the lymph node set, the pelvic floor set, and about 50 more. A
database of echocardiogram reports of intensive care patients holds text only.

Observation on the census: of about 70 dataset papers found by title, about 60 were already in the
census. The paper route adds little; the data hosts (rounds 3 to 6) added far more.

## Next

1. Round 8: code hosts and curated lists.
2. Look up the host of the pancreatic tumour set (Table 2 row 1); it would be the first open
   pancreas tumour set with masks.
