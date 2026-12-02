# 2026-12-01

Current status: [epic 4 status page](../../epics/epic4-public-ultrasound-datasets.md). This note is a dated log and is not kept up to date.

Log of a web search for public ultrasound datasets that are missing from the census of epic 4
(public ultrasound datasets, [DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md),
the epic 4 mission). The census is the 271-row dataset list of the
[stage 1 study](../../literature/epic4-public-ultrasound-datasets-study.md) and its
[eight research notes](../../literature/epic4-public-ultrasound-datasets-notes/). Written by Claude
(Fable 5.2) at the user's request. Not a decision and not part of the census: it lists candidates
for the next research round. Public dataset names only; no project data.

**Trust level of every row below: search summaries only.** No dataset page was opened, no file
was downloaded and no licence text was read. Counts, licences and access terms are as the search
tool reported them and are unverified. "Not seen" means the search summary did not state it.

## Done

- About 95 web searches in two rounds: by organ and disease (testis, bladder, shoulder, wrist,
  uterus, salivary gland, joints, pancreas, vessels, newborn brain and lung, kidney, liver, bile
  ducts, stomach, bowel, ovary, placenta, heart, lung, tendons, airway, soft tissue, spine, teeth,
  eye, lymph nodes, animals), by host (Zenodo, Mendeley Data, figshare, Kaggle, Hugging Face, IEEE
  DataPort, PhysioNet, the RSNA ATLAS catalogue of the Radiological Society of North America, OSF,
  Dryad, Dataverse, Chinese data sites) and by venue (Scientific Data, Data in Brief, the 2026
  challenges of the MICCAI and ISBI conferences, arXiv).
- Each candidate name, DOI suffix or record number was checked by keyword search against the
  stage 1 study, its eight research notes and the dataset records in `docs/datasets/`. A
  candidate is listed below only when nothing matched.
- Nothing was downloaded. No census file, dataset record or board task was changed.

## Observations

| # | Dataset | Organ and content | Size as stated | Host and access as stated |
|---|---|---|---|---|
| 1 | [Gastric ultrasound](https://physionet.org/content/gastric-ultrasound/) (2026-11) | stomach content: empty, clear fluid, solid; healthy adults | 720 acquisitions (240 stills, 480 loops), 30 volunteers | PhysioNet, open access |
| 2 | [Neonatal biliary atresia, gallbladder](https://data.mendeley.com/datasets/pw2w73mg8v/2) (2025-05) | gallbladder region, atresia against not; images and video | not seen | Mendeley Data; licence not seen |
| 3 | [UDDMD-2025, uterine disorders](https://data.mendeley.com/datasets/jps36d9fn9/2) | uterus; images plus a clinical and symptom table | 223 patients | Mendeley Data |
| 4 | [ViTaL](https://arxiv.org/abs/2507.04383) | ovarian tumours, 6 pathology classes, with reports and tabular data | 2,216 images, 496 patients | GitHub (stated in the paper); licence not seen |
| 5 | [OvaTUS-V1](https://sigm-seee.github.io/datasets/Ovarian.html) | ovarian tumours, 6 IOTA-based types, histopathology labels (Vietnam) | not seen | project page; one summary says access is limited to the research team |
| 6 | [CARDIUM](https://bcv-uniandes.github.io/CardiumPage/dataset.html) | fetal congenital heart disease; images plus medical records | not seen | project page |
| 7 | [Diaphragm set](https://data.mendeley.com/datasets/9646jc27n6) ([paper](https://doi.org/10.1186/s12931-025-03325-3)) | diaphragm thickness and motion, with masks | 556 M-mode and 296 B-mode images | Mendeley Data; the record title names another study, to be checked |
| 8 | [Transorbital optic nerve](https://data.mendeley.com/datasets/kw8gvp8m8x/2) (2023) | optic nerve, multicentre, with manual measurements | not seen | Mendeley Data; licence not seen |
| 9 | [ONSD dataset](https://service.tib.eu/ldmservice/dataset/onsd-dataset) (2024) | optic nerve sheath diameter, videos | not seen | TIB data service; no licence stated |
| 10 | [ISBI 2026 foundation model challenge set](https://arxiv.org/abs/2602.01055) | many organs; 27 subtasks (segmentation, classification, detection, regression) | 50,000 images | GitHub (stated in the baseline paper) |
| 11 | [Fine-grained multi-centre, multi-task set](https://zenodo.org/records/8367932) | many organs (not listed in the summary); Quanzhou, China | 120,354 images, 38,875 patients | Zenodo; access and licence not seen |
| 12 | Pancreatic cancer EUS (endoscopic ultrasound) frames, named in [arXiv 2601.05937](https://arxiv.org/abs/2601.05937v1) | pancreas tumour | 16,853 frames, 18 cases | called public; name and host not found |
| 13 | [EUS database of the pancreas](https://nanophotonics.spiedigitallibrary.org/conference-proceedings-of-spie/11583/115830G/Endoscopic-ultrasound-database-of-the-pancreas/10.1117/12.2581321.full) (2020) | cancer, pancreatitis, healthy pancreas | 55 cases | called open; host not found |
| 14 | [Lateral elbow tendinopathy](https://figshare.com/articles/dataset/Ultrasound_findings_in_lateral_elbow_tendinopathy/16713427) | elbow tendon | not seen | figshare |
| 15 | [Rotator cuff tear, contrast-enhanced ultrasound](https://data.mendeley.com/datasets/86yst6346m) | shoulder | 97 cases | Mendeley Data; may hold tables only |
| 16 | [Union Hospital report pairs](https://ieee-dataport.org/documents/ultrasonic-report-data) | thyroid, breast and liver examinations with Chinese reports | 4,109 examinations, 2 to 5 images each | IEEE DataPort; terms not seen |
| 17 | [Paired multi-frame images and radiologist reports](https://data.mendeley.com/datasets/jcx53ry56w/1) | organs not seen; image sets with reports | 256 studies | Mendeley Data; research use |
| 18 | Ovarian tumour B-mode and contrast-enhanced set (seen under the [IEEE DataPort ultrasound keyword](https://ieee-dataport.org/keywords/ultrasound)) | ovarian tumours, some with lesion outlines | 324 bags | IEEE DataPort; record page not found |
| 19 | [EchoVLM-Thyroid](https://huggingface.co/datasets/chaoyinshe/EchoVLM-Thyroid) | thyroid | not seen | Hugging Face, contact form; CC BY-SA 4.0 |
| 20 | [SonoInstruct](https://huggingface.co/datasets/Ssdaizi/SonoInstruct) | multi-organ images with question-answer pairs | not seen | Hugging Face; licence not seen; image origin unknown |
| 21 | [Cervix videos, uterine isthmus contractions](https://data.mendeley.com/datasets/s27zfxgbpj/1) (2023) | cervix in the second trimester; clips over 15 minutes | 30 pregnancies | Mendeley Data |
| 22 | [Carotid ultrasound with optoacoustic images](https://zenodo.org/records/17238247) (2025-09) | carotid artery | 10 participants | Zenodo, CC BY 4.0 |
| 23 | [Multi-anatomical ultrafast set](https://zenodo.org/records/22936172) (2026) | raw radio-frequency signals, several anatomies | not seen | Zenodo; landing page for metadata |
| 24 | [Pig ovarian follicles](https://data.mendeley.com/datasets/z6p55dvbxj) (2024) | animal ovary, 4 follicle size classes | 868 images | Mendeley Data |
| 25 | [Dairy cow udder](https://data.mendeley.com/datasets/2c3xf92pk4) (2022) | animal mammary gland, echotexture | not seen | Mendeley Data |

Table 1. Candidate datasets not found in the epic 4 census, from web search summaries of
2026-12-01. Rows 1 to 11 look the most useful; rows 12, 13 and 18 lack a confirmed host; rows 24
and 25 are animal data. None is verified.

| # | Lead | Content as stated | Why it is only a lead |
|---|---|---|---|
| 1 | [TesticulUS-Real](https://huggingface.co/datasets/AImageLab-Zip/TesticulUS) | testis masks; 1,053 images, 2 centres; an older part is synthetic | account on the authors' site needed; CC BY-NC-SA 4.0 |
| 2 | [TAT-Det](https://zenodo.org/records/21861476) (2026-08) | torsion of the testicular appendage in children; 2,600 images, 1,203 patients | Zenodo record with restricted access |
| 3 | [Dataset for DentScanNet](https://zenodo.org/records/20468531) (2026-05) | periodontal ultrasound of the full mouth, landmark and region masks | Zenodo record with restricted access |
| 4 | [Cesarean scar defect set](https://arxiv.org/abs/2605.26774) | 1,111 images and 16 videos with masks | promised on Kaggle after the paper is accepted |
| 5 | [UNGT](https://arxiv.org/abs/2502.14915) | nasogastric tube, liver, stomach, pancreas; 493 images, 110 patients | promised on GitHub on publication |
| 6 | [Paris focal liver lesions](https://atlas.rsna.org/cards/36fadb2c-ff84-4310-bf48-1b1fa8fac50e) (paper doi:10.1148/ryai.210110) | cyst, haemangioma, focal nodular hyperplasia, adenoma, metastasis, hepatocellular carcinoma; 2,551 images, 1,026 patients | catalogue card and code found; no image download found |
| 7 | [Breast lesions, multivendor and multicentre](https://atlas.rsna.org/cards/4c713465-a84b-4ae3-9c92-9536e78f215e) | B-mode and colour Doppler, pathology labels | catalogue card; download terms not seen |
| 8 | [Thyro-LMD](https://research.nottingham.edu.cn/en/publications/thyro-lmd-a-benchmark-dataset-and-sample-driven-data-loading-atte/) (2026) | thyroid, multi-label with a long-tailed label distribution | no download found |
| 9 | RFCHD, named in [arXiv 2609.31376](https://arxiv.org/pdf/2609.31376) | fetal heart disease in families with a recurrence | called public; no page found |
| 10 | [Duke spleen set](https://arxiv.org/abs/2305.05732v1) | spleen in chronic liver disease, some with ascites; 6,322 images, 69 patients | access route not seen |
| 11 | [Parathyroid localisation](https://data.mendeley.com/datasets/43fx6tx2xv/1) (2026-07) | inferior parathyroid glands | described as raw record data; may hold no images |
| 12 | [EchoCardio-FMC-718](https://data.mendeley.com/datasets/nvx2kchfyh/1) (2026-06) | 718 colour Doppler echocardiogram reports | text reports, no images |

Table 2. Leads that are gated, not yet released, not confirmed public or possibly without images,
from web search summaries of 2026-12-01.

Searches that found no public ultrasound dataset: bladder, salivary gland, joint synovitis, carpal
tunnel (median nerve), pyloric stenosis, intussusception, hydronephrosis, pneumothorax, abdominal
aortic aneurysm, inferior vena cava and jugular vein, newborn brain, newborn lung, fractures,
scoliosis, superficial soft tissue masses, trauma free fluid, clinical elastography images, and
pets or horses. An empty search is not proof that no dataset exists.

Other observations:

- The RSNA ATLAS catalogue (dataset and model cards with a DOI each) is not among the sources of
  the stage 1 study. A March 2026 press release puts it at over 230 cards in 31 subspecialties.
- The search tool is weak for Kaggle, Hugging Face, Zenodo and the Chinese data sites: site-limited
  queries mostly returned papers, not dataset pages. The search APIs of those hosts would do better.
- Several Mendeley Data and Zenodo summaries show dates or titles that do not fit their content
  (Table 1 row 7 is one). Each must be read on its own page before use.

## Next

1. Open each page of Table 1 and Table 2 and record licence, file list, size and access, under the
   retrieval rules still open in [DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md)
   point 4 (the open points of the epic 4 mission) and the licence rule of
   [DEC-143](../../decisions/DEC-143-public-sets-no-licence-usable.md) (sets with no licence stated are usable).
2. Add the confirmed ones to the census in research round 2 of the stage 1 study (its Section 12).
3. For epic 3 (spot liver diseases), check first whether the Paris focal liver lesion images
   (Table 2 row 6) can be obtained from the authors, and what the Quanzhou set (Table 1 row 11) holds.
4. Query the host search APIs (Zenodo, Mendeley Data, figshare, Hugging Face, Kaggle) and read the
   RSNA ATLAS catalogue; these need a go-ahead under the command policy because they reach outside services.
