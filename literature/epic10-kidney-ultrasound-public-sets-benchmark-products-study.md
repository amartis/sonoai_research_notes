# Kidney ultrasound: public sets, benchmarks, open models, cleared products and product value (study for epic 10)

- **Date:** 2026-12-03.
- **Written by:** a Claude Sonnet agent in an `/assist` session (the research-assistant session type of
  [DEC-167](../decisions/DEC-167-assist-session-type-research-assistant.md), theory mode), at the user's request. It joins the findings
  of two earlier lookup agents (public sets; market) with four new lookups.
- **For:** epic 10 (kidney disease ultrasound diagnosis). Its mission is proposed in [DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md) (the epic 10 mission)
  and discussed in [DIS-097](../discussions/DIS-097-epic10-kidney-ultrasound-diagnosis-mission-data-reference-standard-benchmark-topics.md) (the epic 10 mission discussion); neither is accepted yet. The two records were written after this
  study and are not quoted here. This study gives facts for three choices: what to train on, what to hold out, and what a product could be worth.
- **Nothing is decided here.** Section H is a short list of leads, not a decision.
- **How the sources were checked.** "Verified" means that an agent fetched the page, record or abstract and read the stated fact on
  2026-12-03. "Unverified" means inferred, taken from a secondary source, or not readable. "Weak source" means a search-engine summary
  or a press-style page. "Record only" means a repository record whose paper was not read. The numbered sources are at the end
  ([Sources](#sources)).
- **Patient data.** No dataset, image or project table was downloaded, opened or read
  ([DEC-052](../decisions/DEC-052-privacy-covers-images-tables-readable-after-asking.md), the rule that images are patient data and
  tables need an ask). Only public metadata pages, abstracts, papers and one 100-row label file of a public Kaggle set (read by the
  earlier agent) were used. Working files stayed in the session scratchpad.
- **Sister studies:** the breast study of epic 9 has the same shape ([epic 9
  study](epic9-breast-ultrasound-public-sets-benchmark-study.md)); the general market study is [market study
  v2](market-strategy-ultrasound-ai-study-v2.md) (sections 4 and 5, the market and the competitors), which I do not repeat.

## Terms and abbreviations

- **CKD:** chronic kidney disease. **eGFR:** estimated glomerular filtration rate (a blood-test measure of kidney function). **SFU:**
  Society for Fetal Urology (its 5-grade scale grades hydronephrosis). **Hydronephrosis:** swelling of the kidney from urine that
  cannot drain. **ADPKD:** autosomal dominant polycystic kidney disease.
- **URI-CAD:** Ultrasound Renal Imaging, Computer-Aided Diagnosis (a 1,985-image kidney set from Madrid). **Open Kidney:** the Open
  Kidney Ultrasound Dataset (Vancouver, 514 images, outlines only). **TRUSTED:** a paired 3D ultrasound and CT kidney set. **USIK:**
  Unfiltered Sonographic Images for Kidney Study.
- **Stone set:** the Mendeley set "Kidney Ultrasound Images Stone and No Stone", already in the project as
  [kidney-stone-no-stone.md](../../docs/datasets/public/kidney-stone-no-stone.md).
- **UltraBench 2, U2-BENCH, FM_UIA:** public benchmark suites for ultrasound models (section C).
- **Dice:** overlap of two outlines (1.0 perfect). **AUC:** area under the ROC curve (1.0 perfect). **ICC:** agreement of two measurements. **CC BY, BY-NC, BY-SA, BY-ND, CC0:** Creative Commons licences (attribution; plus non-commercial, share-alike or no derivatives; public domain).
- **510(k):** the US FDA route for clearing a device as equivalent to an earlier one. **FDA:** US Food and Drug Administration. **CE:**
  the European conformity mark. **NMPA, MFDS, CDSCO:** the drug and device regulators of China, South Korea and India.
- **Patient-level split:** all images of one patient stay on one side of a train and test split (an image-level split can leak).
  **Reference standard:** what the label is checked against (biopsy, CT, follow-up, blood value, or only a reader's opinion of the
  image). **B-mode:** the ordinary grey-scale ultrasound picture.

## 0. Summary

1. **There is one good public set for kidney disease findings on 2D ultrasound: URI-CAD** (Madrid, 2024, 1,985 images, one image per
   clinical case, 450 healthy and 1,535 pathological, 2 global and 9 local findings with boxes, a kidney outline). Its limits: one
   hospital, one scanner type (Toshiba Xario-660a), the reference is two nephrologists reading the image (no biopsy, CT or blood
   value), no fixed test split, and the licence is CC BY-NC 4.0 (non-commercial) [1][2]. Section A.
2. **Everything else is weak for diagnosis.** Open Kidney has outlines of 514 kidneys and no disease label [3]. The stone set (already
   in the project) has a stone or no-stone label of unknown source, no patient grouping, and processed images [6]. TRUSTED is 3D [4].
   The Dhaka abdominal set has a kidney class and a normal or abnormal label, but its kidney counts are not published and "abnormal" is
   not defined [5].
3. **Missing as public data (section G):** hydronephrosis grades, chronic kidney disease with eGFR or biopsy, transplant rejection,
   kidney tumour, polycystic kidney, fetal kidney. None was found. Absence of a hit is not proof of absence (the search was by script
   over open record interfaces only).
4. **Data problems (section B):** three sets with copies on other hosts under other licences; processed images sold as data;
   multi-organ sets that repackage Open Kidney and others; Open Kidney has licence statements that differ on redistribution (section B5, corrected 2026-12-10); some "kidney" sets are
   CT or synthetic; one paper claims 99.8% on hydronephrosis from a histology set.
5. **No leaderboard with a kidney disease task was found** (section C). The only kidney tasks in benchmarks are outline tasks on Open
   Kidney (best published capsule Dice about 0.82 to 0.94 depending on the split; the four kidney regions at most 0.487 Dice in
   UltraBench 2 [15]). The three published splits of Open Kidney differ, so the numbers do not compare.
6. **Open models (section D):** UltraSam, OpenUS, USF-MAE and UniUSNet have seen Open Kidney in pre-training (the OpenUS case is a
   conflict between two sources). SAMUS, USFM and several others have not, or do not say. None was trained or tested for kidney
   disease. A model that saw a set cannot be compared fairly on it.
7. **Cleared products (section E):** I found no cleared product that diagnoses a kidney disease from ultrasound. What exists: kidney
   length and width measurement inside GE machines (K231966, 2023), bladder volume tools, and a CT kidney volume tool. Outside the US,
   not checked in the official registers.
8. **Product value (section F):** need is large (788 million adults with CKD in 2023 [28]; stones in 6.4% to 8.8% of adults [28]). The
   lookup agent ranks a normal or abnormal screen and point-of-care hydronephrosis first. This is its judgement, not a verified result.
   Market size for kidney ultrasound AI: no figure found; none claimed.
9. **Open questions for the user** are in [Limits](#limits). Nothing in this file needs a table read.

## A. Public kidney ultrasound sets

All sets below are 2D B-mode unless stated. "In the project" means a record under `docs/datasets/public/`; only the stone set has one
(checked with the project's find tool for "kidney": no other record).

**Table 1. Public kidney ultrasound sets found, 2026-12-03.** "Reference" is how the label was made. "Role" is the lookup agent's
proposal for epic 10, not a decision. Sources in brackets.

| Set (year, source) | Size | Labels | Reference | Licence, access | In project | Proposed role |
|---|---|---|---|---|---|---|
| **URI-CAD** (Madrid, 2024) [1][2] | 1,985 images (450 healthy, 1,535 pathological); 1 image per case | kidney outline; 2 global and 9 local findings with boxes | 2 nephrologists reading the image, consensus; no biopsy, CT or blood value | CC BY-NC 4.0; open download (about 2.3 GB) | no | **sealed external benchmark** (best available) |
| **Open Kidney** (Vancouver, 2022-23) [3] | 514 images, 514 patients | capsule and 3 regions as polygons; view; native or transplant only in free-text comments | 2 sonographers; no disease label | CC BY-NC-SA 4.0, strict reading binds (section B5, corrected 2026-12-10); form with manual review | **yes** (2026-12-10) | **training and validation** for outlines; not a disease benchmark |
| **Stone and No Stone** (Mendeley, 2024) [6] | 9,416 images (4,414 normal, 5,002 stone) | stone or no stone | not stated | CC BY 4.0 on Mendeley; copies under other licences | **yes** | training and validation only |
| **Dhaka abdominal organs** (2025) [5] | 5,468 images, 563 patients, 10 organ classes incl. kidney; kidney count not stated | organ class; normal or abnormal | 2 radiologists, separate batches; no CT or blood value | CC BY 4.0 on the landing page; Kaggle copy CC BY-NC-SA 4.0 | no | training and validation (weak), after removing duplicates |
| **FOCUS-7D, M2-US, USenhance** (multi-organ, 2023-26) [10] | 11,002; 67,620; 2,464 images | segmentation, classification or enhancement; kidney share not stated | annotators | CC BY 4.0 (FOCUS-7D, M2-US) | no | at most training; check source overlap first |
| **TRUSTED** (3D US plus CT, 2025) [4] | 48 patients, 96 kidneys | kidney outline, 7 landmarks | 2 radiographers, STAPLE consensus (an algorithm that merges outlines) | CC BY 4.0 data | no | not usable for diagnosis |
| **USIK** (Iran, 2026) [7] | 97 images, 47 patients | none; normal-looking kidneys | one sonographer | CC BY 4.0 | no | not usable (could serve as a normal domain check) |
| **Kidney Failure Ultrasound** (Kaggle, from a Zindi challenge) [8] | about 137 files; 100 labels | kidney failure yes or no | not stated | licence "Unknown"; text says academic, non-commercial | no | not usable as benchmark |
| **GUS portable** (Harvard Dataverse, 2025) [9] | 169 patients, genitourinary images | device datasheet | device comparison, not disease | CC0 1.0 | no | not usable for diagnosis; second-device check (unverified value) |

Caption: nine public kidney-related ultrasound sets or set groups, with size, label, reference standard, licence, project status and
proposed role. The kidney image count of the multi-organ sets is not published.

**URI-CAD** (the one usable benchmark candidate; details from the lookup of 2026-12-03).

- **Findings.** The paper (J Imaging Inform Med 2024) names 2 global findings, poor corticomedullary differentiation and hyper-echoic
  cortex, and 9 local ones: simple cyst, complicated cyst, pyramid, hydronephrosis, lithiasis (stone), angiomyolipoma, solid renal
  mass, cortex thinning, cortex eschar [1] (verified, PMC full text).
- **Counts per finding: not found in text.** The paper shows the distribution only as a figure (its Fig. 6); I did not open figures. It
  states that lithiasis, angiomyolipoma, solid mass, cortex thinning and cortex eschar were too rare to train alone and were merged
  into one "others" class, which gives 6 classes plus healthy [1]. So several findings have few cases; the exact numbers need the label
  file (a table read, see Limits).
- **Size.** The DataCite record lists three files of 75.7 MB, 2.30 GB and 10 kB (zip, zip, text) [2] (verified, record only). JPG
  images, 375 to 600 by 382 to 810 pixels [2]; 93% transverse and 7% longitudinal views [1].
- **Patients.** The number of patients is not stated. The paper says one image per clinical case, 2009 to 2018 [1], so about 1,985
  patients is likely (inference, unverified).
- **Readers.** Two nephrologists (25 and 10 years of experience) annotated each case independently, and disagreements were settled by
  discussion; both were blind to the patient record [1]. Whether the two separate labels are shipped is not stated in the record or the
  paper (unverified); the description speaks of the final annotation only. No agreement statistic was found in the text I read.
- **Licence.** The DataCite record gives "Reconocimiento-NoComercial 4.0 Internacional (CC BY-NC 4.0)" with the link to the Creative
  Commons deed, and open access [2] (verified). The paper itself is CC BY 4.0 [1]; that covers the article, not the data.
- **Use.** Published results used 5-fold cross-validation over all 1,985 images, not a fixed test split [1]. If epic 10 uses it as a
  sealed external benchmark, the team would fix its own split once and seal it.

**Open Kidney** [3]. One random frame per patient (514 patients, adults, 2015 to 2019, native and transplanted kidneys); capsule and
three compartments (cortex, medulla, central echo complex) outlined by two sonographers. No disease label: the diseases named in the
paper (diabetes, IgA nephropathy, hypertension) are not per-image labels. A split by patient is possible by construction. The image
table lists the scanner make and model.

**Dhaka abdominal set** [5]. The record gives 5,468 unique images of 563 patients from one hospital in Dhaka, ten classes (abdominal
aorta, gallbladder, hepatic vein, kidneys, liver, ovaries, pancreas, portal vein, spleen, and a pelvic urinary and reproductive class).
**Lookup 2:** the number of kidney images is **not stated** (only the whole-set totals: Radiologist 1, 2,775 organ images, 2,012 normal
and 796 abnormal; Radiologist 2, 656 normal and 269 abnormal; a patient folder with 170 patients and 2,326 images) (verified, landing
page). **What "abnormal" covers is not defined.** The only named abnormal class is ascites (fluid in the abdomen), which is not a
kidney finding, and the text warns users to double-check labels. A diagnosis spreadsheet exists for the 170 patients (not read). No
peer-reviewed paper for the set was found; a related SPIE 2025 paper is about organ classification [5]. The Kaggle copy of this set
(`sifatkarim/ultrasound-organ-dataset-abdominal-us-images`) is 291 bytes in size, so it is only a stub (verified, Kaggle list). Use:
kidney normal-or-abnormal is too weak to train a diagnosis.

**Stone set** [6]. Already in the project; the record notes that no paper is cited, that the images were processed to 512 by 512
pixels, and that patient grouping is not possible.

## B. Known data problems

**B1. No patient grouping.** The stone set has several scanner models and centres and no patient id [6]. The Zindi set has no ids [8].
A random split of either will leak images of one patient into both sides. Any accuracy quoted for them, including the "above 95% to
99%" claims in many papers (not read), cannot be trusted as generalisation. URI-CAD and Open Kidney avoid this by having one image per
case or patient [1][3].

**B2. Copies on other hosts with other licences.** The stone set exists as four public copies: Mendeley (CC BY 4.0 [6]), Kaggle
`gurjeetkaurmangat/...` (CC0), Kaggle `imtkaggleteam/...` (CC BY-SA 4.0) and Kaggle `makiw4/...` (licence "Unknown"), all with about
the same size (225 to 227 MB) (verified, Kaggle list). It also sits inside the 3MOT-US collection (figshare). Open Kidney is also
inside UltraBench 2, U2-BENCH, UniUSNet's training set, UltraSam's US-43d and OpenUS's list, and probably FOCUS-7D and M2-US
(unverified for the last two) [15][20][21][22]. A set used as the sealed benchmark must be removed from the training pool in every
copy. The Dhaka set has a CC BY 4.0 landing page and a CC BY-NC-SA Kaggle copy [5].

**B3. Processed or augmented images shipped as data.** The stone set's images are processed ("implemented") to a common size, so they
are not raw scanner output [6]. The Dhaka set reuses the same images in several overlapping folders (the authors say so) and some
images carry text overlays; the authors ship text-box coordinates from a text detector so users can mask them [5]. A model can learn
from such marks instead of the kidney (a shortcut).

**B4. Multi-organ sets that repackage others.** FOCUS-7D (7 organs incl. kidney) and M2-US (30+ structures) are re-packages of other
public sets, with no paper found and the kidney share not stated [10]. Their kidney part may be Open Kidney or the stone set. Check
source overlap before counting them as new data.

**B5. The Open Kidney licence conflict.** The repository README says CC BY-NC-SA with a registration form and manual review and no
redistribution [3]. The arXiv paper says CC BY 4.0 [3]. UltraBench 2 treats the set as under a research usage agreement that forbids
redistribution [15] (verified, appendix B.3). I could not settle which text binds.
[DEC-143](../decisions/DEC-143-public-sets-no-licence-usable.md) (a set with no stated licence is usable; stated licences still bind)
points at the stricter reading: treat the set as non-commercial and not redistributable.

**Correction, 2026-12-10 (checked when the set was downloaded, [TASK-434](../../backlog/tasks/task-434%20-%20Epic-10-download-Open-Kidney-kidney-compartment-outlines-Vancouver-after-the-users-registration-to-the-common-box-public-folder-under-its-strictest-licence-reading-with-its-dataset-record-DEC-174.md), the Open Kidney download).** The arXiv statement above is
wrong: the paper's text (version 2) says CC BY-NC-SA, and the arXiv page gives CC BY-NC-SA 4.0 for both versions. So the repository
and the paper agree. What remains open is only redistribution: the authors' datasheet says registration includes a research use
agreement, which fits the UltraBench 2 reading. The strict reading of
[DEC-174](../decisions/DEC-174-epic10-dhaka-download-open-kidney-registration.md) point 4 (non-commercial, never redistributed) still binds.

**B6. Sets often mistaken for ultrasound.** Kaggle "CT Kidney" (12,446 CT slices, about 203 scans, 517 exact duplicates per a Kaggle
audit) and KSSD2025 are **CT**. CT2USforKidneySeg (GPL 2) and "US simulation and segmentation" (CC BY-NC 4.0, Kaggle) are **synthetic
or simulated** ultrasound [11]. None is a diagnosis set. The Roboflow Universe "ultrasound normal kidney" set (1,080 images, listed in
the SonoDQS catalogue) belongs to the scraping route of epic 2 (Roboflow Universe scraping), not here. A Zenodo series from Uzbekistan
(four records) has text only as far as I saw (unverified).

**B7. A paper whose data does not match its claim.** The PeerJ Computer Science 2024 hydronephrosis paper (99.8% accuracy) states that
its data come from Kaggle `hubmap-kidney-segmentation`, which is histology, not ultrasound [12]. Do not cite it as ultrasound evidence.

**B8. A 44,880-image kidney set with no location (lookup 4).** The Interdiscip Sci 2024 paper builds "a novel, well-annotated dataset
containing 44,880 US images" for kidney segmentation and calls it "the large, well-annotated kidney US public dataset"; DeepLabv3+
reached Dice 89.76% [13] (verified, abstract by Europe PMC). **Where it is hosted: not found.** The Springer page could not be read by
script (it returned a 3 kB stub), and searches of Kaggle, Zenodo, GitHub and DataCite for it found nothing. Whether it is public:
**unknown**. Segmentation only, no disease label.

## C. Benchmarks and leaderboards

**No leaderboard with a kidney disease task was found.** Searched: grand-challenge.org (no kidney ultrasound challenge among the 264
hits for "ultrasound"), PhysioNet, The Cancer Imaging Archive, Papers-with-Code-style pages, and Synapse. Kaggle's competition list
needs a login, so Kaggle competitions are **unchecked**. **Lookup 3 (Kaggle and Synapse, metadata only):** Kaggle dataset searches for
kidney, renal, hydronephrosis, polycystic, sonography and CKD ultrasound found only the sets already in Table 1 (stone copies, the
Zindi set, two synthetic sets) plus tabular CKD files with no images; the Dhaka copy on Kaggle is a stub [5]. Synapse (search API,
queries "kidney ultrasound", "renal ultrasound", "hydronephrosis", "kidney sonography") returned no kidney ultrasound set: the hits
were gene-expression projects, TCGA cancer pathology, a CT challenge (KNIGHT) and an elastography arm database (verified for these
queries; other terms not tried).

**Table 2. Benchmarks with a kidney ultrasound task, 2026-12-03.** All kidney tasks are outlines; none is a disease task.

| Benchmark | Kidney task and data | Best published | Source |
|---|---|---|---|
| UltraBench 2 (ML4H 2026) | Open Kidney capsule (2 classes) and 4 regions; 411 train and 103 test images, split stratified by view | capsule Dice about 0.82 to 0.83; regions at most 0.487 Dice for all models; SAMUS first in the kidney regions ranking | [15] |
| U2-BENCH | kidney only in organ detection (Open Kidney as source); 7,241 cases, 23 vision-language models | no kidney score read | [16] |
| FM_UIA 2026 challenge (baseline paper) | 27 subtasks; kidney among them not stated in the abstract | not read | [17] |
| UltraG-Bench, SonoCorpus, Grounding DINO-US-SAM | kidney inside multi-organ suites; Grounding DINO-US-SAM names kidney among 6 organs, 18 public sets | not read | [17] |
| OSF pre-registered protocol | kidney segmentation: Open Kidney (486 images, patient-level split) as internal, TRUSTED (59 kidneys, 39 patients) as external | protocol only, no results | [18] |

Caption: benchmarks and protocols that include a kidney task. "Not read" means only the abstract or record was read.

**Published numbers per set.**

**Table 3. Best published results per kidney set; the splits differ, so the numbers do not compare.**

| Set | Result | Metric and split | Source |
|---|---|---|---|
| URI-CAD | 87.41% AUC healthy against pathological; 81.90% AUC multi-pathological | 5-fold cross-validation over all 1,985 images (3 train, 1 validation, 1 test per round); folds not published as files (unverified) | [1] |
| Open Kidney | capsule Dice 0.85 (nnU-Net); 93.83% (MAT-UNet); about 0.82 to 0.83 (UltraBench 2) | random 80:20 split in the paper; split not read for MAT-UNet; own 411 and 103 split in UltraBench 2 | [3][19][15] |
| TRUSTED | ultrasound Dice 70.51% to 80.70% (4 models); CT 79.63% to 90.09% | segmentation only | [4] |
| 44,880-image set | DeepLabv3+ Dice 89.76% | own split; data location unknown | [13] |
| Stone set | many papers claim above 95% | not read; no patient grouping | [6] |
| Hydronephrosis, children (private) | 51% exact SFU grade, 94% within one grade, 2,420 images, 673 patients | private data; cited from a paper abstract | [29] |

Caption: published results by set. The URI-CAD folds, the three Open Kidney splits and the private data make a direct comparison
impossible; a fair comparison needs the team to re-run the models on one fixed split.

**Human reader numbers on public kidney sets.** Open Kidney: two sonographers, both annotations shipped; inter-rater Dice on 50 images:
capsule 0.93 (SD 0.10), cortex 0.48 (0.37), medulla 0.54 (0.38), central echo complex 0.82 (0.17); intra-rater capsule 0.95 and 0.96
[3] (verified, Table 3 of the paper). Added 2026-12-10: in the released files 121 of 468 images carry the same capsule polygon from both
sonographers, so those pairs are not independent; without them the capsule Dice is 0.928 (n = 347)
(dataset record `docs/datasets/public/open-kidney.md`). TRUSTED: inter-rater Dice above 93% [4]. URI-CAD: two readers, no agreement statistic found.
Dhaka: two radiologists in separate batches, so agreement cannot be computed. **No public kidney set gives several independent reader
labels for disease, and no paper was found that reports human reader accuracy on a public kidney disease set** (absence is not proof).
The low inter-rater Dice for cortex and medulla (0.48 and 0.54) shows how noisy kidney sub-structure labels are even among trained
readers.

## D. Open-weight models that could run on our kidney images

All can run on machine01 with no data leaving it
([DEC-024](../decisions/DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md), the rule that plain data never
leaves machine01). I downloaded no weight. The two earlier files list no models, so this is the short lookup the task asked for:
ultrasound foundation models that name kidney data in pre-training, read from repository READMEs and from the UltraBench 2 paper (its
appendix H, Table 11, marks which of its 12 datasets each model saw in pre-training) on 2026-12-03.

**Table 4. Open ultrasound models and what they have seen of kidney data.** "Saw Open Kidney" is the source's statement; any model that
saw it cannot be fairly tested on it.

| Model | Task | Licence (as found) | Kidney data in pre-training | Source |
|---|---|---|---|---|
| **UltraSam** (Strasbourg) | prompted segmentation; SAM-based | CC BY-NC-SA 4.0 (licence file) | **saw Open Kidney** (listed in US-43d, 43 sets, over 280,000 masks; marked in Table 11) | [15][20] |
| **OpenUS** (2025) | self-supervised backbone (VMamba) | CC BY-NC 4.0 (README badge) | README lists kidneyUS (487 images) in its pre-training table; **UltraBench 2 marks it as not seen: conflict, unresolved** | [15][21] |
| **USF-MAE** (2026) | masked autoencoder backbone, ViT-B | MIT (a repository of that name; unverified that it is the authors') | **saw Open Kidney** (Table 11); pre-trained on OpenUS-46, about 370,000 images from 46 open sets | [15][25] |
| **UniUSNet** (2024) | promptable classification and segmentation | no licence file found | **saw kidneyUS** (one of its ten sets, BroadUS-9.7K) | [22] |
| **SAMUS** (2023) | prompted segmentation | MIT (earlier breast study) | did not see it (its US30K has seven sets, none kidney); best in the kidney-regions ranking of UltraBench 2 after fine-tuning | [15][23] |
| **USFM** (Fudan) | masked-image backbone | CC BY-NC 4.0 (README) | pre-trained on over 2 million images from 12 organs; constituent sets **not disclosed**, so unknown | [15][24] |
| **DeblurringMIM, UltraFedFM, URFM** | backbones | not checked | marked as not having seen Open Kidney (Table 11) | [15] |
| **EchoCare, TinyUSFM** | backbones | not checked | constituent sets not disclosed, unknown | [15] |
| **DINOv3** (general model) | backbone | not checked | no ultrasound knowingly, "not auditable" | [15] |
| **Grounding DINO-US-SAM** | prompted detection and segmentation | not checked | kidney among its 6 organs from 18 public sets (abstract only; which kidney set: not read) | [17] |

Caption: open models that touch kidney ultrasound, with licence and what they saw. Weights, code and licence terms were read from
repositories, not tested.

What this means:

- **None of these models was trained or tested for kidney disease.** Their kidney use is outline segmentation of Open Kidney.
  UltraBench 2 found that ultrasound-specific pre-training still leads on classification, while general models (DINOv3) have caught up
  on segmentation [15].
- **Fair comparison on Open Kidney:** only SAMUS, DeblurringMIM, UltraFedFM and URFM are marked as clean for it [15]. For URI-CAD I
  found no statement that any model saw it; it is newer (2024) and not in the lists I read, but I did not check every model's data list
  (unverified).
- **Licences.** Most weights are non-commercial. Whether [DEC-143](../decisions/DEC-143-public-sets-no-licence-usable.md) (public sets
  without a stated licence are usable) covers weights is the user's call; for a product, CC BY-NC weights would not do.

## E. Cleared products

**Plain statement: I found no cleared product that detects hydronephrosis, stones, cysts, masses or chronic kidney disease from
ultrasound.** Searches of the openFDA 510(k) database for hydronephrosis, nephro and urine returned no ultrasound device. "Kidney" and
"renal" returned one software device (CT) and old dialysis devices.

**Table 5. US-cleared software that touches kidney or urinary tract ultrasound, from the FDA 510(k) database and summary PDFs, read
2026-12-03 (sponsor-written, not peer reviewed).**

| Company, product | Number, date | Claim from the summary | Kind | Verified |
|---|---|---|---|---|
| GE, LOGIQ E10, Auto Renal Measure Assistant | K231966, 2023-11-07 | kidney length (long view), width and height (transverse); test of 30 patients and 60 images; length accuracy 96.45% (CI +-1.26), mean absolute error 0.35 cm; width error 0.38 cm; truth: 2 readers and a nephrologist | ultrasound, measurement | yes (summary PDF) |
| GE, LOGIQ, Auto Abdominal Color Assistant 2.0 | K251985, 2025-10-29 | recognises kidney among abdominal views; criteria at least 0.80 sensitivity, specificity and Dice; 49 subjects | ultrasound, view recognition | yes |
| Exo, Bladder AI | K230497, 2023-06-22 | bladder volume, ages 2 and up; 122 subjects; mean difference 2 mL (limits -42 to 46); ICC 0.98 | ultrasound, bladder | yes |
| Clarius, Bladder AI (K232257, 2023); Butterfly, Auto 3D Bladder Volume Tool (K200980, 2020); Verathon, BladderScan Prime PLUS (K172356, 2017) | 2017 to 2023 | bladder volume by AI outline or scan; Verathon is on the FDA AI list, its AI claim not read | ultrasound, bladder | record yes |
| Exo, AI Platform| Exo, AI Platform 2.2 | K260217, 2026-02-24 | live quality score for abdominal views | ultrasound, quality | record yes; claim from market study v2 |
| Aramis Global AI, AIRA v1 | K261677, 2026-09-15 | kidney volume from CT; 113 CT cases, Dice 0.91 | **CT, not ultrasound** | yes |
| Healthy.io Minuteful-kidney (K222921); Renalytix KidneyIntelX.dkd (DEN200052) | 2023 | urine test app; blood and urine score | not imaging | listed yes |

Caption: cleared products with a kidney or urinary tract link; only the first two touch the kidney on ultrasound, and neither diagnoses
a disease. About 24 conventional (non-AI) bladder scanners also exist (product code IYO, 1985 to 2026).

Points:

- **What a clearance says.** The only cleared kidney ultrasound functions measure size (K231966) or recognise the view (K251985).
  Kidney length and volume are therefore a cleared GE feature already; the value of a size tool alone is low (section F).
- **Limit of this search.** Kidney functions inside a big machine clearance are named only inside the summary text, so a function in
  another maker's summary may be missed. I read GE only. Samsung, Philips, Mindray and Siemens summaries were not read.
- **Outside the US: not checked in the official registers.** The NMPA, MFDS and CDSCO databases were not reachable by script; the CE
  route has no public product list. A web search found no kidney ultrasound AI product for CE, China, Korea, Japan or India, only
  research papers (unverified: absence of evidence). Stone detection has only an ACR draft use case, a CT tool with a CE class I mark
  (StoneChecker) and a therapy device (SonoMotion Stone Clear, DEN230082); all are weak source or not ultrasound diagnosis. KidCAD
  (Children's National, Philips named as a partner) is research software with no regulatory status found (weak source).
- **Research that could lead to a product** [29]: a paediatric hydronephrosis severity index (Cincinnati); a Res-UNet for
  hydronephrosis (3,462 frames of 97 patients and 1,628 frames of 265 controls, 94.6% accuracy for moderate or severe); polycystic
  kidney volume from 3D ultrasound (22 patients, Dice 0.80); small CKD papers. Transplant ultrasound AI: not found.

## F. Clinical need in numbers and a ranking of candidate products

**Table 6. Clinical need, with source and check mark.** "Abstract" means the abstract was read.

| Measure | Number | Source | Check |
|---|---|---|---|
| CKD, adults, 2023 | 788 million (95% uncertainty interval 743 to 843); age-standardised 14.2% | Lancet Global Burden of Disease 2023 [28] | abstract |
| CKD, earlier meta-analysis | 13.4% (11.7 to 15.1) all stages; stage 3 to 5: 10.6% | PLOS One [28] | abstract |
| Kidney stones, US adults 2007-10 | 8.8% (8.1 to 9.5); men 10.6%, women 7.1% | Eur Urol [28] | abstract |
| Kidney stones, China, by ultrasound | 6.4% (5.9 to 6.9), stones of 4 mm or more, n = 9,310 | BJU Int [28] | abstract |
| Congenital hydronephrosis, registries | 11.5 per 10,000 births, 3,648 cases, Europe 1995-2004 | J Pediatr Urol [28] | abstract |
| Simple renal cysts by ultrasound | 0% at 15 to 29 years, 1.7% at 30 to 49, 11.5% at 50 to 70, 22.1% over 70 | Am J Kidney Dis 1993 [28] | title yes; numbers weak source |
| Emergency flank pain | 2,759 patients randomised to point-of-care ultrasound, radiology ultrasound or CT; high-risk diagnoses with complications 0.4% in all arms; less radiation with ultrasound | NEJM [28] | abstract |
| Kidney ultrasound exams per year | none found; NHS England all ultrasound 11.5 million in 2024-25, all body areas | NHS England [28] | total yes; kidney count not found |

Caption: prevalence and use numbers that frame the need. All are population or trial numbers, not market sizes.

**Who would pay (the lookup agent's reading; payer facts not verified, reimbursement not researched).** Hydronephrosis and stone
detection at the point of care: emergency departments and handheld makers; the alternative is CT or a radiologist read (the NEJM trial
shows ultrasound first is safe); no cleared competitor. CKD scoring: nephrology clinics; eGFR and urine tests are cheap and accepted.
Cyst and mass triage: radiology; many incidental cysts, low unmet need. Kidney length and volume: already cleared in GE machines.
Paediatric SFU follow-up: small buyer group. A normal or abnormal screen: handheld makers and health-check chains; nearest competitor
class is Exo-type view guidance.

**Table 7. Ranking of candidate products: the lookup agent's judgement, not a verified result.**

| Rank | Product | Why it ranks here | Main risk |
|---|---|---|---|
| 1 | Normal or abnormal screen, with hydronephrosis and stones as findings | broadest buyer; no cleared competitor; fits B-mode stills | the claim needs a reader study; no public set has the labels |
| 2 | Hydronephrosis at the point of care | clear need; no cleared competitor; large visible sign; papers show feasibility (94.6%) | small published data; grade noise |
| 3 | Paediatric SFU follow-up | strong evidence base | narrow buyer; grading is noisy (51% exact) |
| 4 | Stone detection | need is high (6% to 9% prevalence) | small stones are hard on still images |
| 5 | Cyst and mass triage | volume is high | weaker need; reference needs CT or pathology |
| 6 | CKD scoring | large population | blood tests are cheaper; needs eGFR labels |
| 7 | Kidney length and volume | easy to build | a cleared GE function exists |

Caption: seven candidate kidney ultrasound products ranked by one agent from the facts above. Reimbursement, willingness to pay and
market size were not researched; no market size figure was found, and none is claimed (a press-release figure would be weak source).
Market study v2 rates kidney and gallbladder flags "yes, second step" with uncertain willingness to pay.

## G. Gaps: diagnosis types with no public set

Diagnosis types for which I found **no public ultrasound set with a label** (search by script over Zenodo, Kaggle, Hugging Face,
GitHub, DataCite, Mendeley, figshare, Dryad, IEEE DataPort, Harvard Dataverse, OSF, PhysioNet, TCIA, grand-challenge, Synapse and
Europe PMC; absence is not proof):

| Diagnosis type | Best public coverage | Gap |
|---|---|---|
| Hydronephrosis with a grade (SFU) | URI-CAD has a hydronephrosis box class (count not published) | no graded set; the paediatric work (Toronto, Cincinnati, Children's National) is on private data, with at most links to external sets I could not confirm (unverified) |
| Kidney stones with CT reference | the stone set (reference unknown) | no set with a CT or surgical reference |
| CKD with eGFR or biopsy reference | none; URI-CAD has cortex findings only | no set links the image to a blood value or biopsy |
| Kidney transplant function or rejection | Open Kidney has transplant images but no outcome | none |
| Kidney tumour on ultrasound | URI-CAD has solid renal mass and angiomyolipoma (few cases) | none with a pathology reference |
| Polycystic kidney | none | none (the volume paper uses private data) |
| Fetal and neonatal kidney | none | none |
| Point-of-care or handheld kidney views with labels | GUS (device study only) | none with disease labels |

Caption: eight diagnosis types and the best public coverage found. "Reference" means biopsy, CT, surgery or a laboratory value.

## H. Leads for epic 10 (nothing decided)

1. **Sealed external benchmark.** URI-CAD is the only candidate for findings. If used, fix one patient-level or case-level split once,
   seal it, remove all copies from training, and check that no model in the comparison saw it. The licence (CC BY-NC 4.0) would also
   limit what a product built on it can claim; ask the user.
2. **Training and validation pool.** Open Kidney (outlines), the stone set (stone, with its limits), the Dhaka set (after removing
   duplicate images) and kidney parts of FOCUS-7D or M2-US after an overlap check.
3. **Fair model comparison.** Use SAMUS, DeblurringMIM, UltraFedFM or URFM for Open Kidney comparisons, and treat UltraSam, OpenUS,
   USF-MAE and UniUSNet as having seen it.
4. **Reader ceiling.** No public disease reader number exists; a small reader study on URI-CAD or on project data would give the first
   one.
5. **Product direction.** Two candidates the agent ranks first are a normal or abnormal screen and point-of-care hydronephrosis. Both
   lack a public set with their label (section G), so the data source decides the choice.

## Limits

- **Search method.** Open record interfaces and abstracts by script; no account, no download, no image. A set behind a login, a
  registration form or a paywalled paper may be missed. The Kaggle competition list was not reachable. Synapse was searched with four
  queries only.
- **Not read:** the URI-CAD figure with per-finding counts; per-reader labels; the patient count; most claims on the stone set; the
  kidney content and splits of FOCUS-7D, M2-US and FM_UIA; Samsung, Philips, Mindray and Siemens 510(k) summaries; MedSAM and BiomedCLIP for kidney content; the NMPA, MFDS and
  CDSCO databases.
- **Conflicts left open:** Open Kidney licence (three statements: README, arXiv, UltraBench 2); OpenUS and Open Kidney (README against
  UltraBench 2); Dhaka licence (landing page against the Kaggle copy).
- **Weak sources:** the simple-cyst prevalence numbers (search summary); KidCAD; stone-detection regulatory items.
- **Open question for the user (needs a table read).** Per-finding counts of URI-CAD are not in the paper's text. If the dataset is
  downloaded to the common box public folder, one count over its label file would give them. Per CLAUDE.md, the user's ok covers it
  only if the table is on the task's list. Also: should a non-commercial licence (URI-CAD, Open Kidney) rule a set out as a benchmark
  for a possible product?

## Sources

Each entry: its number, then DOI, URL or FDA number. All read on 2026-12-03 unless stated; the marks are in the text above.

1. **[1]** Molina-Moreno M, et al. URI-CADS, J Imaging Inform Med 37(4):1458-1474 (2024). DOI 10.1007/s10278-024-01055-4, PMC11300425. Read the PMC full text (Europe PMC).
2. **[2]** URI-CAD data record, e-cienciaDatos. DOI 10.21950/0e0ctf. Read the DataCite record (licence, file sizes, description). Code: https://github.com/miguel55/URI-CADS.
3. **[3]** Singla R, et al. Open Kidney Ultrasound Dataset. arXiv 2206.06657; repository https://github.com/rsingla92/kidneyUS; book chapter DOI 10.1007/978-3-031-44521-7_15.
4. **[4]** TRUSTED paired 3D ultrasound and CT. Data DOI 10.6084/m9.figshare.27981050; article Sci Data 2025, DOI 10.1038/s41597-025-04467-1.
5. **[5]** Karim SZ. Abdominal Ultrasound Image Dataset for Organ Classification and Disease Detection (Mississippi State, 2025). DOI 10.54718/LZXF6315, https://scholarsjunction.msstate.edu/research-data/5/ . Related: Proc. SPIE 13458, DOI 10.1117/12.3053222. Kaggle copy `sifatkarim/ultrasound-organ-dataset-abdominal-us-images` (list entry).
6. **[6]** Kaur G, Singh S. Kidney Ultrasound Images "Stone" and "No Stone". Mendeley Data, DOI 10.17632/h6jc4xm4py.1; project record [kidney-stone-no-stone.md](../../docs/datasets/public/kidney-stone-no-stone.md); Kaggle copies `gurjeetkaurmangat/kidney-ultrasound-images-stone-and-no-stone`, `imtkaggleteam/kidney-stone-classification-and-object-detection`, `makiw4/kidney-dataset-stone-and-normal`.
7. **[7]** USIK, Zenodo DOI 10.5281/zenodo.18655057.
8. **[8]** Kidney Failure Ultrasound, Kaggle `zaynebnouiri/renal-data`.
9. **[9]** GUS portable ultrasound, Harvard Dataverse DOI 10.7910/DVN/I1FGPG; related Global Clin Eng J, DOI 10.31354/globalce.v8i1.347.
10. **[10]** FOCUS-7D (figshare 31338496; Zenodo 21806451 and 21806452); M2-US (Zenodo 23558392); USenhance2023 (via the SonoDQS catalogue). Record only.
11. **[11]** CT Kidney (Kaggle `nazmul0087/ct-kidney-dataset-normal-cyst-tumor-and-stone`); CT2USforKidneySeg (Kaggle `siatsyx/ct2usforkidneyseg`); US simulation and segmentation (Kaggle `ignaciorlando/ussimandsegm`); Kaggle list 2026-12-03.
12. **[12]** Hydronephrosis detection paper, PeerJ Comput Sci 2024. DOI 10.7717/peerj-cs.1797.
13. **[13]** Khan R, et al. Transformative Deep Neural Network Approaches in Kidney Ultrasound Segmentation, Interdiscip Sci 2024. DOI 10.1007/s12539-024-00620-3. Read the abstract (Europe PMC, Crossref); the Springer page was not readable.
14. **[14]** SonoDQS catalogue of 72 public ultrasound sets, npj Digit Med 2025. DOI 10.1038/s41746-025-02162-4.
15. **[15]** UltraBench 2, arXiv 2609.28610 (v2), https://arxiv.org/abs/2609.28610 . Read the HTML (Tables 3, 11; appendices A, B, H).
16. **[16]** U2-BENCH, arXiv 2505.17779.
17. **[17]** FM_UIA baseline paper, arXiv 2602.01055; UltraG-Bench, arXiv 2609.30928; SonoCorpus and SonoBase, arXiv 2609.19230; Grounding DINO-US-SAM, arXiv 2506.23903. Abstracts only.
18. **[18]** Pre-registered kidney segmentation protocol, OSF DOI 10.17605/osf.io/tx7rn.
19. **[19]** MAT-UNet for kidney ultrasound, Diagnostics 2025. DOI 10.3390/diagnostics15151978.
20. **[20]** UltraSam, https://github.com/CAMMA-public/UltraSam (README datasets table; licence file).
21. **[21]** OpenUS, https://github.com/XZheng0427/OpenUS (README datasets table; licence badge).
22. **[22]** UniUSNet, https://github.com/Zehui-Lin/UniUSNet (README, BroadUS-9.7K list).
23. **[23]** SAMUS, https://github.com/xianlin7/SAMUS (README, US30K list).
24. **[24]** USFM, https://github.com/openmedlab/USFM (README, licence).
25. **[25]** USF-MAE: described in [15] (appendix A.4); repository https://github.com/Yusufii9/USF-MAE and Hugging Face `1aurent/vit_base_patch16_224.usfmae` (search lists only; not opened).
26. **[26]** FDA 510(k) summary PDFs: K231966 (https://www.accessdata.fda.gov/cdrh_docs/pdf23/K231966.pdf), K251985 (pdf25), K230497 (pdf23), K261677 (pdf26); K232257, K200980, K172356, K260217, K222921, DEN200052 by record.
27. **[27]** FDA list of AI-enabled devices, HTML, 1,614 rows, fetched 2026-12-03.
28. **[28]** Clinical need: Lancet GBD 2023 CKD, DOI 10.1016/s0140-6736(25)01853-7; CKD meta-analysis, DOI 10.1371/journal.pone.0158765; stones in US adults, DOI 10.1016/j.eururo.2012.03.052; stones in China, DOI 10.1111/bju.13828; congenital hydronephrosis, DOI 10.1016/j.jpurol.2008.08.010; simple cysts (Ravine 1993), DOI 10.1016/s0272-6386(12)70338-4; flank pain trial, NEJM, DOI 10.1056/nejmoa1404446; NHS England diagnostic imaging data 2024-25.
29. **[29]** Kidney ultrasound AI research: paediatric hydronephrosis index, Sci Rep 2024, DOI 10.1038/s41598-024-72271-9; SFU grading CNN, Front Pediatr 2020, DOI 10.3389/fped.2020.00001; Res-UNet hydronephrosis, Ultrasound Med Biol 2022, DOI 10.1016/j.ultrasmedbio.2022.10.001; polycystic kidney volume, Abdom Radiol 2022, DOI 10.1007/s00261-022-03521-5; CKD papers, DOIs 10.1111/nep.14376 and 10.1080/0886022x.2024.2417740.
