# Epic 9 reference standard of UDIAT and of the TFUSL and TUHD datasources inside BUS-CoT, from their papers

[TASK-439 (epic 9 reference standard of UDIAT, TFUSL and TUHD)](../../../backlog/tasks/task-439%20-%20Epic-9-reference-standard-of-UDIAT-and-of-the-TFUSL-and-TUHD-datasources-inside-BUS-CoT-from-their-papers-with-DOI-and-quoted-sentence-record-DIS-101-open-question-3-DEC-173-rule-4.md) for open question 3 of [DIS-101 (epic 9 dataset preparation, splitting and benchmark proposals)](../../discussions/DIS-101-epic9-dataset-preparation-splitting-benchmark-proposals.md) and rule 4 (reference type tag on every result line) of [DEC-173 (epic 9 reference standard and human reader ambiguity)](../../decisions/DEC-173-epic9-reference-standard-reader-ambiguity.md). Date: 2026-12-04. Agent: `dev02/data-t439-reference-standards`.

**Status: read from public text only (papers, dataset pages, supplements); no project data, no table, no image. Nothing is decided here; the tags in the answer are proposals for the user.**

**Terms.** The *reference standard* (proposed term T439-1) is how benign or malignant was established for a lesion (biopsy, histology, follow-up, or a radiologist's reading). A *public set* is a collection published by others, kept apart from the project datasets; a *datasource* is one origin of images ([glossary](../../../docs/glossary/global-glossary.md)). UDIAT is a public breast ultrasound set (163 images, Spanish hospital; "Dataset B" of Yap et al.), also copied inside BUS-CoT (the datasource field `BUDIAT`); BUS-CoT is a public breast ultrasound set of 11,439 images that mixes 11 datasources; TFUSL (The Free Ultrasound Library) and TUHD (Thammasat University Hospital data) are two of them ([datasources inside BUS-CoT](breast_e9_buscot_datasources.md), [TASK-431](../../../backlog/tasks/task-431%20-%20Epic-9-count-per-datasource-inside-the-public-set-BUS-CoT-usable-images-with-mask-and-class-after-dropping-the-copies-lesion-types-against-the-100-lesion-gate-DEC-172-rule-4-DEC-171-rule-8.md)). The *reference type tag* (proposed term T439-2) is the label that rule 4 of DEC-173 puts on every result line. Its values are: biopsy; biopsy or follow-up; pathology field of the public set; not stated.

## Answer

Table 1. Reference standard stated by the source of each of UDIAT, TFUSL and TUHD, the tag proposed for it under rule 4 of DEC-173, and how sure the reading is.

| Datasource | What the source says about the reference standard | Evidence | Proposed tag (rule 4 of DEC-173) | Confidence |
|---|---|---|---|---|
| UDIAT (163 images; 53 malignant and 110 benign by the paper, 54 and 109 by BUS-CoT) | Not stated. The paper names the diagnoses (for example invasive ductal carcinoma) but not how they were established; only the lesion outlines are said to come from radiologists. | Yap et al., DOI [10.1109/JBHI.2017.2731873](https://doi.org/10.1109/JBHI.2017.2731873), section on datasets | **not stated** (copies of UDIAT in dataset version 261023 (the project's labeled ultrasound dataset) take the same tag, rule 4) | High that the paper does not say; I read the whole accepted manuscript text, 9 pages |
| TFUSL (2,472 images in BUS-CoT) | Not stated for the library. The BUS-CoT supplement describes it only as an open educational resource with categories; per-case notes on the site were not readable by script (the pages need a browser). Inside BUS-CoT the class comes from the BUS-CoT field `pathology`. | BUS-CoT supplement Table 2, text below; BUS-CoT paper, DOI [10.1038/s41597-026-06702-9](https://doi.org/10.1038/s41597-026-06702-9) | **pathology field of the public set** (BUS-CoT) | Medium: the field is as good as BUS-CoT's own statement, which is general ("confirmed histopathology categories") and not per datasource |
| TUHD (886 images in BUS-CoT) | Not stated. The source site and the papers describe images, Doppler and elastography images, and radiologist-drawn outlines; none of the pages I could read says how benign or malignant was established. | Site of the Thammasat database (http://onlinemedicalimages.com); Keatmanee et al., DOI [10.1016/j.ultras.2017.12.008](https://doi.org/10.1016/j.ultras.2017.12.008) (abstract only); Rodtook et al., DOI [10.1016/j.patcog.2018.01.032](https://doi.org/10.1016/j.patcog.2018.01.032) (full text not read) | **pathology field of the public set** (BUS-CoT) | Low to medium: the two papers' full texts were behind a paywall, so a "biopsy" statement in them cannot be ruled out |

No source I could read states biopsy or follow-up for any of the three. The honest tags are therefore "not stated" for UDIAT and, for TFUSL and TUHD, "pathology field of the public set", which rests on one general BUS-CoT sentence, not on a statement from the datasource itself.

## UDIAT

Paper found: Yap MH, Pons G, Marti J, Ganau S, Sentis M, Zwiggelaar R, Davison AK, Marti R. Automated breast ultrasound lesions detection using convolutional neural networks. IEEE J Biomed Health Inform 2018;22(4):1218-1226. DOI https://doi.org/10.1109/JBHI.2017.2731873. Read: the accepted manuscript (University repository copy, https://openaccess.uoc.edu/items/faa72b65-4a5f-490c-9710-a652fd0074fd, handle http://hdl.handle.net/10609/93200); not the publisher PDF. Supplement 2 of BUS-CoT cites it as the source of UDIAT ("Dataset B").

Quoted (section on the datasets): "Dataset B was collected in 2012 from the UDIAT Diagnostic Centre of the Parc Taulí Corporation, Sabadell (Spain) with a Siemens ACUSON Sequoia C512 system 17L5 HD linear array transducer (8.5 MHz). The dataset consists of 163 images from different women [...] Within the 163 lesion images, 53 were images with cancerous masses and 110 with benign lesions." And: "Note that in both datasets the lesions were delineated by experienced radiologists."

I searched the whole text for biopsy, patholog, histolog, follow-up and confirmed: none appears. So the reference standard is **not stated** in the paper. The diagnosis names (40 invasive ductal carcinomas, 4 ductal carcinomas in situ, 2 invasive lobular carcinomas, 7 other malignant; 65 unspecified cysts, 39 fibroadenomas, 6 other benign) suggest tissue typing, but that is my inference, not a statement.

Small difference: the paper counts 53 malignant and 110 benign; BUS-CoT's supplement says 54 and 109, and the inventory of the BUS-CoT field gives 109 benign and 54 malignant ([epic 9 inventory](breast_e9_inventory.md), Table 7). The label count differs by 1 image; not reconciled.

## TFUSL

Source named by BUS-CoT: The Free Ultrasound Library (SonoSkills and FUJIFILM Healthcare Europe), https://www.ultrasoundcases.info (cited in the BUS-CoT supplement as reference 20, no DOI, 2023). BUS-CoT supplement Table 2 lists it as: "TFUSL [20] 577 cases. The Free Ultrasound Library by SonoSkills and FUJIFILM Healthcare Europe. Categories: Benign (244), Malignant (130), Pitfall cases (51), Prosthesis (59), Male breast (38), Axilla (26), Elastography (21), 3D imaging (8)." License: open educational resource. A paper (Medical & Biological Engineering & Computing) that also used the site names a hospital, "Breast Ultrasound Database, Gelderse Vallei Hospital in Ede, the Netherlands. http://www.ultrasoundcases.info" (Karunanayake and Makhanov, DOI [10.1007/s11517-024-03026-x](https://doi.org/10.1007/s11517-024-03026-x), reference list, abstract page only).

No paper describes the library as a dataset. The site's front page and FAQ page carry no sentence on how a case's diagnosis is established; the case pages load their text with scripts and I could not read them by script. So: **not stated** for the library; whether single case texts say "biopsy" or "histology" is not checked (it would need a browser view of case text, with no image opened; it is a per-case source, so it cannot give one tag for the whole datasource anyway).

Inside BUS-CoT the class is the BUS-CoT `pathology` field. BUS-CoT states (DOI [10.1038/s41597-026-06702-9](https://doi.org/10.1038/s41597-026-06702-9), Methods, annotation): "Finally, they completed diagnosis annotation by assigning BI-RADS scores and correlating imaging features with confirmed histopathology categories." and (data collection): "Data collection followed the breast cancer pathological categories as specified by the WHO Classification of Tumours." Its introduction adds: "Histopathology is determined by microscopic examination of biological tissues and reveals structural abnormalities and cellular changes". The paper does not say, per datasource, where the pathology value came from. The field also holds "follow-up" for 22 images ([BUS-CoT record](../../../docs/datasets/public/bus-cot.md)), which shows that not every value is a tissue result.

## TUHD

Origin named by BUS-CoT supplement Table 2: "TUHD 180 images from 180 patients. Thammasat University Hospital, Thailand. Lesion segmentation masks provided by expert radiologists. Available by request." It gives no reference for TUHD.

Source pages and papers found:

- The database site (http://onlinemedicalimages.com, Biomedical Engineering Unit, Sirindhorn International Institute of Technology, Thammasat University): "[...] presents a database of ultrasound images of breast cancer provided by the Department of Radiology of Thammasat University and Queen Sirikit Center of Breast Cancer of Thailand. The database includes ultrasound, Doppler and elasticity images along with the ground truth hand-drawn by leading radiologists of these centers." It asks users to cite Rodtook et al., Pattern Recognition 79:172-182 (2018), DOI https://doi.org/10.1016/j.patcog.2018.01.032 (DOI from Crossref; full text and abstract not read, paywalled). The menu has an entry "Medical Records"; I did not open it.
- Keatmanee C, Chaumrattanakul U, Kotani K, Makhanov SS. Ultrasonics 2019;94:438-453, DOI https://doi.org/10.1016/j.ultras.2017.12.008 (abstract through Europe PMC, PMID 29477236): "[...] tested [...] on 90 ultrasound images from a database collected by the Thammasat University Hospital of Thailand. The ground truth was hand-drawn by three leading radiologists of the hospital." The abstract says nothing on benign or malignant.

So the reference standard is **not stated** in what I could read. The sizes also differ: the BUS-CoT supplement says 180 images from 180 patients; the BUS-CoT field holds 886 images with 276 patient ids (usable: 677 images, 269 ids, [TASK-431](../../../backlog/tasks/task-431%20-%20Epic-9-count-per-datasource-inside-the-public-set-BUS-CoT-usable-images-with-mask-and-class-after-dropping-the-copies-lesion-types-against-the-100-lesion-gate-DEC-172-rule-4-DEC-171-rule-8.md)). So the datasource TUHD inside BUS-CoT is probably larger than, or different from, the 180-image database; I did not resolve this, and it lowers the confidence that the Thammasat papers describe all of it.

## What I checked and could not read

Table 2. Sources checked for this record, the route used and what could be read.

| Item | Route | Result |
|---|---|---|
| BUS-CoT paper and its supplement | Nature full text, supplement PDF | Read; no statement per datasource |
| UDIAT paper | author manuscript from a repository | Read whole text |
| TUHD papers (Rodtook 2018, Keatmanee 2019) | Crossref, Europe PMC, OpenAlex | abstract of Keatmanee only; Rodtook none |
| Artificial-life paper that uses the Thammasat and library data (DOI [10.1007/s11517-024-03026-x](https://doi.org/10.1007/s11517-024-03026-x)) | publisher abstract page | abstract and reference list only; full text paywalled |
| TFUSL case pages | the site's own pages | not readable by script |

## Open questions for the user

1. **Tags for TFUSL and TUHD.** Question: tag both "pathology field of the public set" (BUS-CoT's field) or "not stated"? Recommendation: "pathology field of the public set", since BUS-CoT states the field is built from confirmed histopathology categories and its WHO categories. Why: the tag is about the field we actually use, and it keeps rule 5 of DEC-173 (the bar of rule 7 of [DEC-168](../../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md) holds on every held-out datasource group, and "meets the bar against a tissue reference" is written only from lines tagged biopsy, biopsy or follow-up, or pathology field) usable on these datasources. Best alternative: "not stated", which wins if the user wants no sentence about a tissue reference to rest on a general BUS-CoT sentence. Cost to reverse: low, the tag is a label on result lines.
2. **UDIAT stays "not stated"** unless the user asks for the data request page or the authors: the paper does not say. Cost to reverse: low.
3. A look at the full text of Rodtook 2018 (publisher access) could settle TUHD; I did not try to get it around the paywall.
