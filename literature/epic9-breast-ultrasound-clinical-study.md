# Breast diseases on B-mode ultrasound, ambiguity of the diagnosis and human reader performance: a literature study for epic 9 (breast ultrasound diagnosis)

- Date: 2026-12-03. Written by a Claude Sonnet agent in an /assist session (theory mode, the
  research assistant session) at the user's request.
- For: research epic 9 (breast ultrasound diagnosis). Its mission is **not yet decided**; this
  study is background for that decision. It is the breast counterpart of the epic 5 study
  [epic5-liver-disease-continuum-label-ambiguity-study.md](epic5-liver-disease-continuum-label-ambiguity-study.md)
  (liver as a continuum; its Section 5.1 "Four kinds of between, four tools" is reused here).
- How: on 2026-12-03, about 60 papers were looked up in public indexes (Europe PMC, by script).
  For each, title, authors, journal and year were checked against the index record. **Abstracts
  were read, not full papers**, with two exceptions where the open-access full text was also
  searched by keyword: the BUSI dataset paper [53] and the BI-RADS 4 study [2]. Section 9 lists
  every source with what was read. Numbers are as the abstract states them; none was
  reproduced. A statement without a checked source is marked "unverified". No paper was saved.
  The ACR (American College of Radiology) BI-RADS manual itself was not available; the ACR page
  gave no category ranges, so the ranges in Section B come from a paper that quotes them [2].
- No project table or image was read. No patient data is used.
- **Nothing is decided here.** Section 6 holds proposals only. This is background, not
  clinical advice; anything that sets ground truth needs a doctor's confirmation
  ([docs/medical/README.md](../../docs/medical/README.md)).

Terms and abbreviations. **B-mode**: the ordinary grey-scale ultrasound image. **BI-RADS**:
Breast Imaging Reporting and Data System of the ACR, a report scheme with a word list
(lexicon) and final categories 0 to 6. **Mass**: a lesion with a border (the project's "spot");
**diffuse**: change with no border. **DCIS**: ductal carcinoma in situ (cancer still inside the
milk ducts). **IDC / ILC**: invasive ductal / lobular carcinoma. **TNBC**: triple-negative breast
cancer. **Phyllodes tumour**: a rare fibro-epithelial tumour that looks like a fibroadenoma.
**Core biopsy (CNB)**: needle sample for pathology. **PPV / NPV**: positive / negative predictive
value (share of positive / negative calls that are right). **Kappa**: agreement between readers
beyond chance (0 = chance, 1 = perfect; 0.41 to 0.60 is usually called moderate, 0.61 to 0.80
substantial). **AUC / AUROC**: area under the receiver operating characteristic curve.
**CAD / DS**: computer-aided diagnosis / decision support. **HHUS / ABUS**: handheld / automated
breast ultrasound. **Reader**: the person who reads or labels an image.

## 0. Summary

1. **The label is not just "benign or malignant".** Benign breast disease is a set of
   histology types: in 9,087 biopsied women 67% had non-proliferative lesions, 30%
   proliferative without atypia, 4% atypical hyperplasia [8]. In 206 biopsy-proven benign
   BI-RADS 4 lesions the commonest were normal-looking tissue (28.6%), fibroadenoma (19.9%)
   and fibrocystic change (9.2%) [2]. Public sets use 2 classes [54], [55], 3 classes with a
   "normal" class [53], [56], or add a BI-RADS category [54] (Table 1).
2. **BI-RADS is an ordered scale with percent ranges per step**: category 3 at most 2%,
   4A above 2 to 10%, 4B above 10 to 50%, 4C above 50 to below 95% [2] (as quoted from the
   ACR 2013 edition; Table 2).
3. **Readers agree only moderately.** Kappa for the final category was 0.28 to 0.61 across four
   studies of 63 to 267 lesions [28]-[30], [32]. Margin is the weakest descriptor (kappa 0.26 to
   0.40) and orientation or shape the best (0.43 to 0.70) (Table 3).
4. **The 4A/4B/4C steps are not reproducible.** The share of cancers in 4A was 6% in one study
   [28] and 26% in another [30]; the 2009 study of 267 masses called the split "poorly
   reproducible" [29] (Table 4).
5. **The reference standard is uncertain too.** Of 7,350 DCIS cases at core biopsy, 25.9%
   (95% CI 22.5 to 29.5) held invasive cancer at excision [15]. Benign calls often rest on
   2-year follow-up, not biopsy [34], [57].
6. **Operator dependence is large for the image itself.** Eleven breast radiologists scanning
   the same 10 women found 55% of 968 possible lesion detections; lesions of 3 mm or less were
   found 18% of the time and lesions over 11 mm 97% [33].
7. **Human benchmark.** Ten board-certified radiologists reached AUROC 0.924 +/- 0.02 in the
   NYU reader study; their AI reached 0.962 on that set and 0.976 on 44,755 test exams [38].
   Fifteen readers reached mean AUC 0.83 alone and 0.87 with decision support on 900 lesions
   [39]. A claim of "human level" has to beat roughly 0.83 to 0.92 on a set with biopsy
   reference, and the number depends on the test set (Section D).
8. **Some cancers look benign and some benign lesions look malignant.** TNBC has sonographic
   features more often seen in benign masses (33 TNBC among 315 cancers) [19]; benign
   fibroepithelial lesions and phyllodes tumours overlap (694 lesions, 58.4% fibroadenoma)
   [10]; granulomatous mastitis mimics DCIS (290 patients) [20]; a DCIS inside a fibroadenoma
   was scored benign by an AI tool in one case report [26].
9. **Differences from liver ultrasound** (Section E): lesion-centred images with a strong
   reference, several images per lesion and patient (patient-grouped splits needed [59]),
   Doppler and elastography frames in the same exam [38], [45], [61], and pixel scale or
   markers embedded in some public sets [59] (one marker claim unverified, see Limits).
10. **Training tools in breast ultrasound are thin.** For kind 1 (neighbouring grades) there
    are BI-RADS-aware models [45], [46], [48]; for kind 4 (readers differ) there is one noisy
    label method [49] and reader-variability measures [39], [42]. For kinds 2 and 3 and for
    selective prediction (abstain when unsure) no breast-ultrasound source was found; the
    general sources of the epic 5 study apply (Section C.5).

## A. Diseases and label sets

### A.1 What B-mode shows

Table 1 lists the findings the questions named, with what the sources I read say. "Spot" means
a lesion with a border; "diffuse" means no border. Where I found no indexed source the cell
says so; the other cells are limited to what an abstract states.

| Finding | Spot or diffuse (my reading of the sources) | Common? | Can mimic cancer? | Source read |
|---|---|---|---|---|
| Simple cyst, complicated cyst | Spot. Complicated = cyst with internal debris | Very common; mostly BI-RADS 2 or 3 | Complex cystic and solid masses need biopsy; in 175 cystic lesions none of 95 types I to IV was malignant, 7 of 27 type V and 33 of 53 type VI were | [13], [14] |
| Fibroadenoma | Spot | Most common benign solid mass in the biopsy series: 19.9% of 206 benign BI-RADS 4 lesions | Yes, overlaps phyllodes tumour | [2], [10] |
| Phyllodes tumour | Spot | Rare | Looks like fibroadenoma; histology itself is hard (overlap, subjective grading) | [9], [10], [11] |
| Papilloma (intraductal) | Spot, in or near a duct | Less common (4.4% of benign) | Atypia raises upgrade to cancer to 32-36%; no atypia about 1.4% | [2], [17] |
| Fat necrosis | Spot, varied | Uncommon | "Ranges from typically benign to worrisome for malignancy" | [12] |
| Mastitis, abscess, granulomatous mastitis | Spot or regional | Chronic mastitis 6.3% of benign | Granulomatous mastitis mimics DCIS; inflammatory cancer vs mastitis is a studied problem | [2], [20], [21] |
| Galactocele | Spot (milk cyst) | No indexed review found; only a 2026 case report | Case report: ruptured galactocele mimicked implant rupture and infection | [58] |
| Lipoma, hamartoma | Spot | No review found; only two 2025 case reports for hamartoma | Hamartoma: typical benign look, but atypical ones needed biopsy | [60]; lipoma: **no source found** |
| Fibrocystic change, adenosis, fibrosis | Mostly diffuse | 9.2% of benign biopsied lesions | The base of "non-proliferative" disease | [2], [8] |
| DCIS | Spot or ductal; often subtle | Part of cancers | 25.9% of DCIS at core biopsy hold invasive cancer; DCIS can sit inside a fibroadenoma | [15], [26] |
| IDC, ILC | Spot; ILC more subtle | Most cancers | Circumscribed forms exist | [27], [19] |
| Axillary lymph nodes | Spot (node) | Common in cancer staging | Size criterion: sensitivity 48.8% to 87.1%; morphology: 26.4% to 75.9% (16 studies) | [18], [27] |
| Implants | Spot or rim (device) | Silent rupture 14.0% of 584 screened women by high-resolution ultrasound | Rupture can mimic infection, galactocele can mimic rupture | [24], [25], [58] |
| Male breast: gynaecomastia | Diffuse or subareolar | Frequent cause of male breast enlargement | Ultrasound used to find suspicious features | [22], [23] |

Table 1. Breast findings on B-mode, grouped as questions A asked. The "spot or diffuse"
column is my reading of the descriptions in the abstracts and is not a stated classification
in the sources. Counts are as the source states them; no indexed sources were found for
lipoma, galactocele (beyond a case report) and DCIS-specific ultrasound reviews.

### A.2 Which label sets are used

| Dataset or study | Images; patients | Label set | Reference for the label | Source |
|---|---|---|---|---|
| BUSI (Egypt, 2018, LOGIQ E9 systems) | 780 images; 600 women (the table in the paper adds up to 830: benign 487, malignant 210, normal 133) | 3 classes: normal, benign, malignant, plus masks | Not stated in the paper text I searched | [53] |
| BUS-BRA (Brazil, four scanners) | 1,875 images; 1,064 women | 2 classes (722 benign, 342 malignant lesions) plus BI-RADS 2 to 5 plus masks; fixed cross-validation folds | Biopsy-proven; BI-RADS by a senior ultrasonographer | [54] |
| BrEaST (Poland, 2024) | 256 scans; 256 patients | Benign, malignant, normal; BI-RADS features and lexicon; histopathology class | Follow-up care or core biopsy | [55] |
| BUS-UCLM (Spain, 2022-23, one scanner) | 683 images; 38 scans | 3 classes: 419 normal, 174 benign, 90 malignant; masks | Expert radiologists (reference type not stated in the abstract) | [56] |
| OASBUD (Poland, raw radio-frequency signals) | 100 lesions (52 malignant, 48 benign); 78 women | 2 classes | Malignant: core biopsy; part of benign: 2-year observation | [57] |
| Yap et al. Dataset B | 163 images (53 malignant, 110 benign) | 2 classes, lesion detection | Not stated in abstract | [62] |
| BUSI-WHU (analysed 2026) | 927 lesions; 816 patients | 2 classes | Not stated in abstract | [59] |
| Ciritsis 2019 (not public) | 1,019 images; 582 patients | 5 classes: no tissue, normal, BI-RADS 2 (cysts, nodes), BI-RADS 3, BI-RADS 4-5 | Reports, histology, follow-up | [46] |
| Gu 2022 (not public) | 14,043 images; 5,012 women; 32 hospitals | benign vs malignant | prospective BI-RADS and biopsy (abstract) | [44] |

Table 2 (data side). Label sets of public and reported breast ultrasound sets. No public set
found carries the histology subtype (fibroadenoma, papilloma, and so on) except BrEaST, whose
histopathological classification is mentioned in its abstract [55]; "carries" there means
mentioned, not checked.

Two points follow. First, "benign" lumps together a dozen histology types (Table 1). Second,
the 3-class sets add "normal" images, which is a different task (finding no lesion) from
separating benign from malignant.

## B. BI-RADS: categories, lexicon, and its use as an ordered label

The lexicon words for ultrasound are mass shape, orientation, margin, lesion boundary, echo
pattern, posterior acoustic features and calcifications [28]-[30]. BI-RADS-Net lists the five
it predicts as shape, orientation, margin, echo pattern and posterior features [48].

| Category | Meaning (general knowledge; ACR page not read: **unverified**) | Likelihood of malignancy as quoted in a paper from the ACR 2013 edition [2] |
|---|---|---|
| 0 | Incomplete, needs more imaging | not stated in sources read |
| 1, 2 | Negative; benign | not stated in sources read |
| 3 | Probably benign (follow-up instead of biopsy) | at most 2% (stated as "<2%" in [2]) |
| 4A | Low suspicion | above 2 to 10% |
| 4B | Moderate suspicion | above 10 to 50% |
| 4C | High suspicion | above 50 to below 95% |
| 5 | Highly suggestive of cancer | not stated in sources read (95% or more is my recollection, **unverified**) |
| 6 | Known biopsy-proven cancer | not applicable |

Table 3. BI-RADS final categories and the ranges quoted in [2]. The fifth edition summary [1]
describes the atlas as a lexicon, a report structure and an audit frame; its abstract has no
ranges.

How BI-RADS looks as a label. It is **ordinal** (3 < 4A < 4B < 4C < 5) and also a **risk
statement** (a probability range). It is a judgement of a reader, so it carries the reader's
noise (Section C). A paper quoting the category 4 range says 4 spans the "widest range of
likelihood" [3]. Studies use it three ways: as a 2-class label made from the category [49]
(which creates noisy labels; Section C.5), as a 4- or 5-class target [46], and as a risk score
to predict next to descriptors [45], [48].

Descriptor values predict malignancy in a known way. In 403 solid masses: spiculated margin
86% malignant (19 of 22), irregular shape 62%, non-parallel orientation 69%; circumscribed
margin 90% benign, parallel orientation 78%, oval shape 84% [6]. In 750 solid nodules, a
benign-looking class (thin pseudocapsule, ellipsoid, few lobulations) had NPV 99.5% and the
rest had 98.4% sensitivity [5].

## C. Ambiguity

### C.1 Do readers agree?

| Study (readers; lesions) | Final category | Shape | Orientation | Margin | Boundary | Echo | Posterior | Calcification |
|---|---|---|---|---|---|---|---|---|
| Lazarus 2006 [28] (5; 94 lesions, US+mammography for final) | 0.28 (US and mammography together) | 0.66 | 0.61 | 0.40 | 0.69 | 0.29 | 0.40 | not in abstract |
| Lee 2008 [30] (4; 150) | 0.61 | 0.49 | 0.56 | 0.33 | 0.59 | 0.37 | 0.49 | 0.61 |
| Abdullah 2009 [29] (5; 267 masses) | 4A/B/C poorly reproducible | 0.64 | 0.70 | 0.36 | 0.48 | 0.58 | 0.47 | not in abstract |
| Park CS 2015 [32] (5; 63) | 0.48 | 0.54 | 0.43 | 0.26 | 0.29 | 0.43 | 0.44 | 0.30 |
| Santana 2009 [7] (3; 601 nodules) | not in abstract (good) | 0.61 | not in abstract | 0.65 (circumscribed) | not in abstract | not in abstract | not in abstract | 0.63 |

Table 4. Agreement between readers (kappa) for BI-RADS ultrasound descriptors and the final
category, from abstracts. Kappa types differ (Cohen, Aickin, Fleiss); the studies differ in
readers, case mix and image sets, so the numbers are indicative, not pooled. Santana 2009 says
the final-category agreement was "good" without a number in the part I read.

Reading the table: margin is low in four of five studies (0.26 to 0.40; 0.65 is the one
exception, for "circumscribed" only [7]). Agreement for the final category is moderate at best.
Intra-reader (same reader twice): substantial to perfect for almost all descriptors in [30];
kappa 0.37 to 0.75 over 8 observers and 40 images [31], rising to 0.73 to 0.87 when categories
are grouped as 2-3 against 4-5 [31]. A larger drop-off is in the split of category 4:

| Study | PPV 4A | PPV 4B | PPV 4C | PPV 5 | n |
|---|---|---|---|---|---|
| Lazarus 2006 [28] | 6% (6 of 102) | 15% (17 of 110) | 53% (48 of 91) | 91% (71 of 78) | 94 lesions x 5 readers |
| Lee 2008 [30] | 26% | 89% | 90% | 97% | 150 lesions x 4 readers |
| Ghunaim 2024 [2] | about 2% or below (mean of 2 raters, as the paper states) | 2 to below 10% | above 70% | not applicable | 247 BI-RADS 4 lesions |
| ACR range quoted in [2] | above 2 to 10% | above 10 to 50% | above 50 to below 95% | | |

Table 5. Observed share of cancers (PPV) per BI-RADS 4 subcategory against the ACR range.
The studies differ by a factor of about 4 in 4A. In [2] the 4A and 4B PPVs fell below the ACR
range; the authors link this to a low prevalence of cancer and large malignant lesions.

Between the two radiologists of [2], weighted kappa for the category was 0.79 (95% CI 0.73
to 0.85, 247 lesions), with significant disagreement on density, shape, echo pattern,
vascularity and borders. So a very high category agreement can coexist with disagreement on
descriptors.

Where disagreement concentrates: margin and echo pattern (descriptors); the 4A to 4C split
(category); and small lesions and malignant lesions (a trend to lower concordance in [29]).
The 3-versus-4A boundary (the biopsy / no-biopsy boundary) has no direct kappa in the abstracts
I read. The category-3 safety is stated by NPV: 99% to 100% for category 3 [7] and 95% in [30];
445 probably-benign masses followed for 2 to 5 years had a false-negative rate of 0.2% (1 of
448) [34]. Whether disagreement concentrates at 3 against 4A: **unverified**, no source read.

### C.2 What B-mode cannot separate

- **Fibroadenoma against phyllodes tumour.** The consensus review says the distinction of
  benign phyllodes from cellular fibroadenoma "is fraught with difficulty, due to overlapping
  microscopic features" [9]. On ultrasound, 694 fibroepithelial lesions (405 fibroadenomas, 289
  phyllodes tumours) were separable only by group differences in age, size and body mass [10];
  a 2026 radiomics study of 1,950 lesions states that the two have "overlapping US appearances"
  [11].
- **Circumscribed or benign-looking cancer.** TNBC differed from other cancers (33 of 315) and
  some of its sonographic criteria are "more likely to be associated with benign masses" [19].
  In the cystic-lesion series, 16 of 36 circumscribed cystic masses with a solid part were
  malignant (44%) [13]. A case report (n = 1) of grade III DCIS inside a long-standing
  fibroadenoma shows an oval, parallel, circumscribed mass that an AI tool called BI-RADS 2 [26].
- **Mastitis against cancer.** Granulomatous lobular mastitis against DCIS: 128 against 162
  patients; a nomogram of age, size, margin and calcification features was built because
  clinical and imaging features overlap [20]. A 2024 study of 101 Asian women with signs of
  inflammation compared inflammatory cancer against mastitis on ultrasound [21]; I read only
  its aim (results not read).
- **Papillary lesions.** Upgrade to cancer after biopsy: 1.4% (no atypia, concordant) to 32 to
  36% (atypia), from an umbrella review whose six reviews all had critically low quality
  ratings [17].
- **Cysts.** Complicated cysts are the "most challenging" [14]; none of 95 simple, clustered,
  thin-septa or complicated cysts was malignant [13].
- **Fat necrosis** ranges from benign to worrisome [12].

### C.3 How uncertain is the reference?

| Reference problem | Number | Source |
|---|---|---|
| DCIS at core biopsy turns out invasive at excision | 25.9% (95% CI 22.5 to 29.5), 52 studies, 7,350 DCIS cases | [15] |
| Same, by needle type (428 core biopsies of ADH or DCIS) | DCIS to invasive 21% (14-gauge automated) vs 10% (11-gauge vacuum-assisted); ADH to cancer 44% vs 19% | [16] |
| Papilloma upgrade | 1.4% (concordant, no atypia) to 32-36% (atypia) | [17] |
| Benign by follow-up, not by tissue | 2-year follow-up used for part of benign lesions | [57]; 2 to 5 years [34]; 12 months in screening trials [35], [36] |
| Cancer in a lesion that was "benign" | one in 448 probably-benign masses | [34] |
| Palpable-lesion bias in a low-screening country | high lesion size, low prevalence of early cancers | [2] |

Table 6. Where the "truth" of a breast ultrasound label can be wrong or incomplete. These are
rates of change of a final diagnosis, not model errors.

### C.4 Operator dependence of the image

Whole-breast ultrasound by hand: with 11 experienced radiologists and 10 women (88 lesions,
mean 6.7 mm), individual radiologists found 49% to 66% of lesions; 18% of lesions of 3 mm or
less and 97% of those over 11 mm; agreement was "substantial for size, location and key
features and moderate for management" [33]. The images in a dataset are what one operator chose
to save. A rapid review calls ultrasound "an operator-dependent examination" [47].

### C.5 The four kinds of "between", mapped to breast ultrasound

The epic 5 study's Section 5.1 (four kinds of "between A and B" and their training tools) is
the frame; its tools and their evidence are in its Section 5.2 and were not rechecked here.

| Kind of "between" | Breast example | What a training target should say | Tools from the literature | Breast-ultrasound source |
|---|---|---|---|---|
| 1. Between two neighbouring grades of one scale | BI-RADS 3 / 4A, 4A / 4B | An order: a near miss costs less | Ordinal targets, soft targets over neighbours (epic 5 study sources 54 to 60) | Models trained on BI-RADS categories or descriptors: [45], [46], [48]; none tests an ordinal loss |
| 2. Two diseases at once | DCIS inside a fibroadenoma; cancer plus nodes; implant plus mass | Both positive (multi-label) | One output per scale | Only a case report [26] and the nodal task [18], [27]; no multi-label breast ultrasound source found |
| 3. The picture cannot tell two apart | Fibroadenoma or phyllodes; GLM or DCIS; benign-looking TNBC | A set of candidate names or the parent class | Candidate-set (partial-label) loss; label hierarchy | The ambiguity is documented [9], [10], [19], [20]; no method paper found |
| 4. Two readers name it differently | Margin kappa 0.26 to 0.40; 4A PPV 6% vs 26% | Both votes, kept | Soft labels from votes; a model per reader; predicting disagreement; an agreed test subset | Variability measured [28]-[32], [39]; decision support raised agreement (Kendall tau-b 0.54 to 0.68 [39]; moderate agreement after CAD [42]); noisy labels from BI-RADS [49]; general review [50] |
| Selective prediction (abstain when unsure) | Low-confidence cases sent to a reader | A "refer" output | Reject option, uncertainty | A test-time adaptation using uncertainty across 4 external sets [51]; no abstention paper found |

Table 7. The four meanings of "between A and B" for breast ultrasound and the tools offered.
"No source found" means none turned up in my index searches, not that none exists.

The one directly relevant method: Cao 2020 builds benign/malignant labels from BI-RADS ratings
because many exams lack biopsy, accepts that they are noisy, and designs a noise-filtering
network (NF-Net) with accuracy 73%, precision 69%, recall 80%, F1 0.74 [49]; these numbers are
from the abstract and the test conditions were not read.

## D. Human performance

| Setting and source | n | Reference | Reader result | Notes |
|---|---|---|---|---|
| Solid nodules, diagnostic, 1995 [5] | 750 nodules | Biopsy | Sensitivity 98.4%, NPV 99.5% for the "benign class" scheme | One expert group, old equipment |
| Screening, elevated risk, dense breasts [35] | 2,637 women with reference | Pathology + 12 months | Combined mammography+US AUC 0.91 (0.84 to 0.96) vs mammography 0.78 (0.67 to 0.87); US biopsy PPV 8.9% (5.6 to 13.3) | Supplemental yield 4.2 per 1,000 (1.1 to 7.2) |
| Same trial, 3 rounds [36] | 2,662 women; 7,473 screens | Pathology + 12 months | Supplemental US yield 3.7 per 1,000 screens (2.1 to 5.8) | More false positives |
| Dense breasts, ABUS adjunct [37] | 15,318 women | Follow-up 1 year | +1.9 cancers per 1,000 (1.2 to 2.7) | 112 cancers: 82 at mammography, 30 added by ABUS |
| NYU reader study [38] | 10 radiologists; test set of 44,755 exams for AI | Biopsy / follow-up (as the paper states in full text; not read) | Readers AUROC 0.924 +/- 0.02; AI 0.962 in reader study, 0.976 on the full test set | With AI: false positives down 37.3%, biopsies down 27.8%, same sensitivity |
| Koios DS reader study [39] | 900 lesions (52.2% benign), 15 readers (11 radiologists) | Histology | Mean AUC 0.83 (0.78 to 0.89) alone; 0.87 (0.84 to 0.90) with support | Tau-b 0.54 to 0.68 between readers |
| S-Detect type CAD [41] | 253 masses, 4 radiologists | Histology | Specificity 72.8-92.5% alone, 82.1-93.1% with CAD; sensitivity 81.3-88.8% vs 86.3-95.0% | Threshold: category 4A or higher |
| CAD and experience [42] | 100 masses (41 malignant), 5 radiologists | Histology | The 2 experienced radiologists' specificity 52.5% and 54.2% alone, 66.1% and 66.1% with CAD | Less experienced readers gained in AUC and NPV |
| Generic software vs readers [43] | 632 patients (82 malignant) | Histology or 2-year follow-up | AUC 0.84 software; 0.88 radiologist and resident; 0.79 medical student | Differences not significant |
| Multicentre China [44] | 5,012 women, external set 397 | Prospective BI-RADS and biopsy | Model AUC 0.913, sensitivity 88.84%, specificity 83.77%; similar to the expert | Higher than 3 inexperienced radiologists |
| Prospective multimodal [45] | 141 patients, 152 lesions (prospective test) | Biopsy-confirmed | Model AUC 0.922 (0.868 to 0.959) bimodal, 0.955 (0.909 to 0.982) multimodal | "as accurately as experienced radiologists" |

Table 8. Reported reader and AI performance in breast ultrasound. Values are from abstracts;
settings differ (case mix, prevalence, whether readers saw clinical data, threshold). Do not
average across rows.

What a "human-level" claim has to beat. On a test set with biopsy reference and a
cancer share of about half, the radiologist means in Table 8 are AUC 0.83 [39] to 0.92 [38].
Sensitivity and specificity depend on the threshold: category 4A or higher gave specificity
72.8% to 92.5% in one study [41]. Experience matters: the two experienced radiologists in
[42] and the less experienced readers both gained from CAD, and in [44] the model beat three
inexperienced radiologists but not the expert. A fair comparison should use the same images,
state the case mix and the share of malignant cases, use a patient-level split, and report
paired differences with confidence intervals (see [docs/writing.md](../../docs/writing.md),
section on numbers and statistics). Screening-setting numbers are very different: biopsy PPV
of 8.9% for ultrasound recommendations [35].

## E. What differs from liver and gallbladder ultrasound

| Aspect | Breast | Liver or gallbladder (epic 5 study) | Source |
|---|---|---|---|
| Probe and depth | High-frequency linear probe, shallow organ; one example set used an L14-5 linear array | Curved probe, deep organ | [57] |
| What the image shows | A lesion-centred image, label per lesion | A whole-organ texture; label per image or region | [53], [54], [55] |
| Strength of reference | Biopsy for many public sets; 2-year follow-up for some benign | Often no reference in project labels | [54], [55], [57] |
| One lesion, many images | Yes; several images per patient or lesion; 1,875 images of 1,064 women; 14,043 images of 5,012 women | Likely | [54], [44] |
| Patient-level splits | Needed; a 2026 study uses patient-grouped CV because of patient-level leakage and dependence between lesions | | [59] |
| Mixed frames in the exam | B-mode, colour Doppler and elastography | Seldom | [38], [45], [61] |
| Scale and burned-in marks | BUSI-WHU analysis recovered pixel spacing from "dataset-supplied scale factors"; callipers and text in the image: **no source read** | | [59] |
| Scanner variation | Several scanners in one set [54]; domain shift across equipment named as a main problem for classifiers [51] | | [51], [54] |
| Automated volume scanning | ABUS, a second acquisition type | | [37] |
| Operator | The image is what the operator saved | Same, but organ is larger | [33], [47] |

Table 9. Practical differences for ML between breast and liver B-mode. Rows marked "no source
read" are my knowledge and are unverified. A 2026 preprint on BUSI also names data leakage in
reported results, abstract only [63].

Elastography: the WFUMB (World Federation for Ultrasound in Medicine and Biology) guideline
says strain and shear-wave techniques "have been shown to be highly accurate in
characterizing breast lesions as benign or malignant" and offers a BI-RADS-like probability
scale [61]; frames from these techniques may sit in the same exam.

## 5. Training tools in short (see C.5)

Summary: ordinal BI-RADS or descriptor targets are supported by [45], [46], [48]; noisy labels
by [49], [50]; reader variability by [28]-[32], [39]. Nothing here is tested on a dataset like
ours.

## 6. Proposals for epic 9 (nothing decided)

1. **Two label layers.** Keep a lesion-level histology class (fibroadenoma, papilloma, and so
   on) and the BI-RADS grade as separate fields, not one benign/malignant bit (Table 1, [8]).
2. **BI-RADS as an ordered target**, evaluated at the stable steps (3 or lower, 4, 5, or
   grouped 2-3 against 4-5 [31]) and not at 4A/4B/4C, which are not reproducible [28]-[30].
3. **Descriptors as auxiliary targets** (shape, orientation, margin, echo pattern, posterior
   features, as in [48]).
4. **A candidate-set target for fibroepithelial and papillary lesions** (kind 3 of Table 7).
5. **Report by reference type**: biopsy-proven against follow-up-benign [57], and flag DCIS and
   atypia lesions whose true class may change [15], [17].
6. **Patient-grouped splits**, plus a one-lesion-per-patient check [59].
7. **Reader benchmark**: compare to the readers' AUC 0.83 to 0.92 on the same images, paired,
   with a confidence interval (Table 8).
8. **Audit frames before training** for Doppler, elastography, callipers and text (Table 9).
9. **Ask a breast radiologist** how the project's label would map to BI-RADS and histology
   before any label design; I did not read project tables.

## 7. Questions for a breast radiologist (to be asked before label design)

1. What does the project's "benign" and "malignant" mean for each reader: biopsy, follow-up,
   or the reader's call?
2. Are the images lesion-centred and chosen by the operator?
3. Which images carry callipers, text, Doppler or elastography?

## 8. Limits

- Abstracts only, except two papers' full text searched by keyword [2], [53]. A paper's
  details may qualify its abstract.
- The ACR manual was not read. The category 3, 4A, 4B and 4C ranges come secondhand from a
  2024 paper quoting the 2013 edition [2]. Categories 0, 1, 2, 5, 6 meanings are general
  knowledge and unverified. The BI-RADS 2025 edition was named on the ACR page but not read.
- Searches in Europe PMC returned many 2026 papers for broad queries; the corpus is the
  author's choice, not a systematic review.
- No source was found on lipoma, a galactocele review, DCIS-specific ultrasound features, a
  meta-analysis of reader sensitivity and specificity, calliper or marker shortcuts on public
  breast sets, selective prediction on breast ultrasound or multi-reader soft-label training on
  breast ultrasound. These gaps are the tool search's, not proof of absence.
- Reader studies in Table 8 mix prevalences and thresholds. The NYU reference standard was not
  read.
- BUSI's paper table sums to 830 while its text says 780 [53].
- The studies describe patients and exams. Project labels may be single-image judgements with
  no reference.

## 9. Sources

Each entry: its number within the group, then in bold the number cited in the text.

Read: A = abstract; F = full text searched by keyword. All were looked up on 2026-12-03 in
Europe PMC and matched on title, authors, journal and year.

**BI-RADS, lexicon and descriptor value**

1. **[1]** Spak DA et al. BI-RADS fifth edition: a summary of changes. *Diagn Interv Imaging* 2017;98:179-190. [doi:10.1016/j.diii.2017.01.001](https://doi.org/10.1016/j.diii.2017.01.001). A.
2. **[2]** Ghunaim HA et al. Accuracy of imaging of BI-RADS 4 subcategorizations in breast lesion diagnosis: radiologic-pathologic correlation. *Saudi Med J* 2024;45:1228-1237. [doi:10.15537/smj.2024.45.11.20240001](https://doi.org/10.15537/smj.2024.45.11.20240001). A, F.
3. **[3]** Ghunaim HA. Effect of patient age and breast parenchymal density on BI-RADS-4 subcategorization. *Pak J Med Sci* 2024;40:2356-2362. [doi:10.12669/pjms.40.10.9552](https://doi.org/10.12669/pjms.40.10.9552). A.
4. **[4]** Hooley RJ, Scoutt LM, Philpotts LE. Breast ultrasonography: state of the art. *Radiology* 2013;268:642-659. [doi:10.1148/radiol.13121606](https://doi.org/10.1148/radiol.13121606). A.
5. **[5]** Stavros AT et al. Solid breast nodules: use of sonography to distinguish between benign and malignant lesions. *Radiology* 1995;196:123-134. [doi:10.1148/radiology.196.1.7784555](https://doi.org/10.1148/radiology.196.1.7784555). A.
6. **[6]** Hong AS et al. BI-RADS for sonography: positive and negative predictive values of sonographic features. *AJR* 2005;184:1260-1265. [doi:10.2214/ajr.184.4.01841260](https://doi.org/10.2214/ajr.184.4.01841260). A.
7. **[7]** Santana Montesdeoca JM et al. Diagnostic accuracy and interobserver variability in the BI-RADS ultrasound system. *Radiologia* 2009. [doi:10.1016/j.rx.2009.03.001](https://doi.org/10.1016/j.rx.2009.03.001). A.

**Diseases**

8. **[8]** Hartmann LC et al. Benign breast disease and the risk of breast cancer. *N Engl J Med* 2005;353:229-237. [doi:10.1056/nejmoa044383](https://doi.org/10.1056/nejmoa044383). A.
9. **[9]** Tan BY et al. Phyllodes tumours of the breast: a consensus review. *Histopathology* 2016;68:5-21. [doi:10.1111/his.12876](https://doi.org/10.1111/his.12876). A.
10. **[10]** Holt L et al. Risk stratification of fibroepithelial breast lesions: clinical and ultrasound features associated with fibroadenoma and phyllodes tumors. *Ann Surg Oncol* 2026;33:5567-5573. [doi:10.1245/s10434-026-19349-y](https://doi.org/10.1245/s10434-026-19349-y). A.
11. **[11]** Xue Q et al. Ultrasound-based habitat radiomics for differentiating phyllodes tumor from breast fibroadenoma. *Acad Radiol* 2026. [doi:10.1016/j.acra.2026.09.010](https://doi.org/10.1016/j.acra.2026.09.010). A.
12. **[12]** Taboada JL et al. The many faces of fat necrosis in the breast. *AJR* 2009;192:815-825. [doi:10.2214/ajr.08.1250](https://doi.org/10.2214/ajr.08.1250). A.
13. **[13]** Chang YW et al. Sonographic differentiation of benign and malignant cystic lesions of the breast. *J Ultrasound Med* 2007;26:47-53. [doi:10.7863/jum.2007.26.1.47](https://doi.org/10.7863/jum.2007.26.1.47). A.
14. **[14]** Berg WA et al. Cystic breast masses and the ACRIN 6666 experience. *Radiol Clin North Am* 2010;48:931-987. [doi:10.1016/j.rcl.2010.06.007](https://doi.org/10.1016/j.rcl.2010.06.007). A.
15. **[15]** Brennan ME et al. Ductal carcinoma in situ at core-needle biopsy: meta-analysis of underestimation and predictors of invasive breast cancer. *Radiology* 2011;260:119-128. [doi:10.1148/radiol.11102368](https://doi.org/10.1148/radiol.11102368). A.
16. **[16]** Darling ML et al. Atypical ductal hyperplasia and ductal carcinoma in situ as revealed by large-core needle breast biopsy: results of surgical excision. *AJR* 2000;175:1341-1346. [doi:10.2214/ajr.175.5.1751341](https://doi.org/10.2214/ajr.175.5.1751341). A.
17. **[17]** Zhou Y, Xu L. Malignant upgrade risk and risk-stratified management of breast intraductal papilloma after percutaneous biopsy: an umbrella review. *Front Med* 2026. [doi:10.3389/fmed.2026.1954945](https://doi.org/10.3389/fmed.2026.1954945). A.
18. **[18]** Alvarez S et al. Role of sonography in the diagnosis of axillary lymph node metastases in breast cancer: a systematic review. *AJR* 2006;186:1342-1348. [doi:10.2214/ajr.05.0936](https://doi.org/10.2214/ajr.05.0936). A.
19. **[19]** Wojcinski S et al. Sonographic features of triple-negative and non-triple-negative breast cancer. *J Ultrasound Med* 2012;31:1531-1541. [doi:10.7863/jum.2012.31.10.1531](https://doi.org/10.7863/jum.2012.31.10.1531). A.
20. **[20]** Li Y et al. Development and validation of a nomogram for differentiating granulomatous lobular mastitis from ductal carcinoma in situ. *Front Oncol* 2025. [doi:10.3389/fonc.2025.1668908](https://doi.org/10.3389/fonc.2025.1668908). A.
21. **[21]** Mun HS, Oh HY. Analysis of clinically symptomatic patients to differentiate inflammatory breast cancer from mastitis in Asian women. *Life (Basel)* 2024. [doi:10.3390/life15010005](https://doi.org/10.3390/life15010005). A (aim only used).
22. **[22]** Stoian D, Bena A, Neagoe O. The role of ultrasound in gynecomastia. *Ultraschall Med* 2026;47:122-145. [doi:10.1055/a-2790-6576](https://doi.org/10.1055/a-2790-6576). A.
23. **[23]** Pozza C et al. Management of gynecomastia in adolescence and adults: clinical practice guidelines of the Italian Society of Andrology and Sexual Medicine (SIAMS). *J Endocrinol Invest* 2026. [doi:10.1007/s40618-026-02915-2](https://doi.org/10.1007/s40618-026-02915-2). A.
24. **[24]** Salzman MJ. Silent rupture of silicone gel breast implants: high-resolution ultrasound scans and surveys of 584 women. *Plast Reconstr Surg* 2022. [doi:10.1097/prs.0000000000008632](https://doi.org/10.1097/prs.0000000000008632). A.
25. **[25]** Nam SE et al. Use of high-resolution ultrasound in characterizing a breast implant and detecting a rupture of the device. *Plast Reconstr Surg* 2023. [doi:10.1097/prs.0000000000010201](https://doi.org/10.1097/prs.0000000000010201). A.
26. **[26]** Eren A et al. Grade III ductal carcinoma in situ arising within a long-standing fibroadenoma (case report). *Cureus* 2026. [doi:10.7759/cureus.117009](https://doi.org/10.7759/cureus.117009). A.
27. **[27]** Chung HL et al. Axillary nodal metastases in invasive lobular versus invasive ductal carcinoma: comparison of node detection and morphology by ultrasound. *AJR* 2022. [doi:10.2214/ajr.21.26135](https://doi.org/10.2214/ajr.21.26135). A.

**Agreement, reference and operator**

28. **[28]** Lazarus E et al. BI-RADS lexicon for US and mammography: interobserver variability and positive predictive value. *Radiology* 2006;239:385-391. [doi:10.1148/radiol.2392042127](https://doi.org/10.1148/radiol.2392042127). A.
29. **[29]** Abdullah N et al. BI-RADS lexicon for US: interobserver agreement for assessment of breast masses. *Radiology* 2009;252:665-672. [doi:10.1148/radiol.2523080670](https://doi.org/10.1148/radiol.2523080670). A.
30. **[30]** Lee HJ et al. Observer variability of BI-RADS for breast ultrasound. *Eur J Radiol* 2008;65:293-298. [doi:10.1016/j.ejrad.2007.04.008](https://doi.org/10.1016/j.ejrad.2007.04.008). A.
31. **[31]** Calas MJ et al. Intraobserver interpretation of breast ultrasonography following the BI-RADS classification. *Eur J Radiol* 2010;74:525-528. [doi:10.1016/j.ejrad.2009.04.015](https://doi.org/10.1016/j.ejrad.2009.04.015). A.
32. **[32]** Park CS et al. Interobserver variability of ultrasound elastography and the ultrasound BI-RADS lexicon of breast lesions. *Breast Cancer* 2015. [doi:10.1007/s12282-013-0465-3](https://doi.org/10.1007/s12282-013-0465-3). A.
33. **[33]** Berg WA et al. Operator dependence of physician-performed whole-breast US: lesion detection and characterization. *Radiology* 2006;241:355-365. [doi:10.1148/radiol.2412051710](https://doi.org/10.1148/radiol.2412051710). A.
34. **[34]** Graf O et al. Probably benign breast masses at US: is follow-up an acceptable alternative to biopsy? *Radiology* 2007;244:87-93. [doi:10.1148/radiol.2441060258](https://doi.org/10.1148/radiol.2441060258). A.

**Screening and reader performance**

35. **[35]** Berg WA et al. Combined screening with ultrasound and mammography vs mammography alone in women at elevated risk of breast cancer. *JAMA* 2008;299:2151-2163. [doi:10.1001/jama.299.18.2151](https://doi.org/10.1001/jama.299.18.2151). A.
36. **[36]** Berg WA et al. Detection of breast cancer with addition of annual screening ultrasound or a single screening MRI to mammography in women with elevated breast cancer risk. *JAMA* 2012;307:1394-1404. [doi:10.1001/jama.2012.388](https://doi.org/10.1001/jama.2012.388). A.
37. **[37]** Brem RF et al. Assessing improvement in detection of breast cancer with three-dimensional automated breast US in women with dense breast tissue: the SomoInsight study. *Radiology* 2015;274:663-673. [doi:10.1148/radiol.14132832](https://doi.org/10.1148/radiol.14132832). A.
38. **[38]** Shen Y et al. Artificial intelligence system reduces false-positive findings in the interpretation of breast ultrasound exams. *Nat Commun* 2021;12:5645. [doi:10.1038/s41467-021-26023-2](https://doi.org/10.1038/s41467-021-26023-2). A.
39. **[39]** Mango VL et al. Should we ignore, follow, or biopsy? Impact of artificial intelligence decision support on breast ultrasound lesion assessment. *AJR* 2020;214:1445-1452. [doi:10.2214/ajr.19.21872](https://doi.org/10.2214/ajr.19.21872). A.
40. **[40]** Barinov L et al. Impact of data presentation on physician performance utilizing artificial intelligence-based computer-aided diagnosis and decision support systems. *J Digit Imaging* 2019;32:408-416. [doi:10.1007/s10278-018-0132-5](https://doi.org/10.1007/s10278-018-0132-5). A.
41. **[41]** Choi JS et al. Effect of a deep learning framework-based computer-aided diagnosis system on the diagnostic performance of radiologists in differentiating between malignant and benign masses on breast ultrasonography. *Korean J Radiol* 2019;20:749-758. [doi:10.3348/kjr.2018.0530](https://doi.org/10.3348/kjr.2018.0530). A.
42. **[42]** Park HJ et al. A computer-aided diagnosis system using artificial intelligence for the diagnosis and characterization of breast masses on ultrasound: added value for the inexperienced breast radiologist. *Medicine* 2019;98:e14146. [doi:10.1097/md.0000000000014146](https://doi.org/10.1097/md.0000000000014146). A.
43. **[43]** Becker AS et al. Classification of breast cancer in ultrasound imaging using a generic deep learning analysis software: a pilot study. *Br J Radiol* 2018;91:20170576. [doi:10.1259/bjr.20170576](https://doi.org/10.1259/bjr.20170576). A.
44. **[44]** Gu Y et al. Deep learning based on ultrasound images assists breast lesion diagnosis in China: a multicenter diagnostic study. *Insights Imaging* 2022;13:124. [doi:10.1186/s13244-022-01259-8](https://doi.org/10.1186/s13244-022-01259-8). A.
45. **[45]** Qian X et al. Prospective assessment of breast cancer risk from multimodal multiview ultrasound images via clinically applicable deep learning. *Nat Biomed Eng* 2021;5:522-532. [doi:10.1038/s41551-021-00711-2](https://doi.org/10.1038/s41551-021-00711-2). A.
46. **[46]** Ciritsis A et al. Automatic classification of ultrasound breast lesions using a deep convolutional neural network mimicking human decision-making. *Eur Radiol* 2019;29:5458-5468. [doi:10.1007/s00330-019-06118-7](https://doi.org/10.1007/s00330-019-06118-7). A.
47. **[47]** Brunetti N et al. Artificial intelligence in breast ultrasound: from diagnosis to prognosis, a rapid review. *Diagnostics* 2022;13:58. [doi:10.3390/diagnostics13010058](https://doi.org/10.3390/diagnostics13010058). A.
48. **[48]** Zhang B, Vakanski A, Xian M. BI-RADS-Net: an explainable multitask learning approach for cancer diagnosis in breast ultrasound images. *IEEE MLSP* 2021. [doi:10.1109/mlsp52302.2021.9596314](https://doi.org/10.1109/mlsp52302.2021.9596314). A.

**Training methods**

49. **[49]** Cao Z et al. Breast tumor classification through learning from noisy labeled ultrasound images. *Med Phys* 2020;47:1048-1057. [doi:10.1002/mp.13966](https://doi.org/10.1002/mp.13966). A.
50. **[50]** Karimi D et al. Deep learning with noisy labels: exploring techniques and remedies in medical image analysis. *Med Image Anal* 2020;65:101759. [doi:10.1016/j.media.2020.101759](https://doi.org/10.1016/j.media.2020.101759). A.
51. **[51]** Cho WS et al. Uncertainty-guided steering vector test-time adaptation for the classification of breast ultrasound images. *Ultrason Imaging* 2026. [doi:10.1177/01617346261495108](https://doi.org/10.1177/01617346261495108). A.

**Datasets and technical**

52. **[52]** Guo R et al. Ultrasound imaging technologies for breast cancer detection and management: a review. *Ultrasound Med Biol* 2018;44:37-70. [doi:10.1016/j.ultrasmedbio.2017.09.012](https://doi.org/10.1016/j.ultrasmedbio.2017.09.012). A (not cited in the text except as general review).
53. **[53]** Al-Dhabyani W et al. Dataset of breast ultrasound images. *Data Brief* 2020;28:104863. [doi:10.1016/j.dib.2019.104863](https://doi.org/10.1016/j.dib.2019.104863). A, F.
54. **[54]** Gomez-Flores W et al. BUS-BRA: a breast ultrasound dataset for assessing computer-aided diagnosis systems. *Med Phys* 2024;51:3110-3123. [doi:10.1002/mp.16812](https://doi.org/10.1002/mp.16812). A.
55. **[55]** Pawlowska A et al. Curated benchmark dataset for ultrasound based breast lesion analysis. *Sci Data* 2024;11:148. [doi:10.1038/s41597-024-02984-z](https://doi.org/10.1038/s41597-024-02984-z). A.
56. **[56]** Vallez N et al. BUS-UCLM: breast ultrasound lesion segmentation dataset. *Sci Data* 2025;12:242. [doi:10.1038/s41597-025-04562-3](https://doi.org/10.1038/s41597-025-04562-3). A.
57. **[57]** Piotrzkowska-Wroblewska H et al. Open access database of raw ultrasonic signals acquired from malignant and benign breast lesions. *Med Phys* 2017;44:6105-6109. [doi:10.1002/mp.12538](https://doi.org/10.1002/mp.12538). A.
58. **[58]** Ongkasuwan P. Galactocele rupture causing milk contamination of a prepectoral implant pocket (case report). *Plast Reconstr Surg Glob Open* 2026. [doi:10.1097/gox.0000000000008125](https://doi.org/10.1097/gox.0000000000008125). A. Also in Table 2: **[62]** Yap MH et al. Automated breast ultrasound lesions detection using convolutional neural networks. *IEEE J Biomed Health Inform* 2018;22:1218-1226. [doi:10.1109/jbhi.2017.2731873](https://doi.org/10.1109/jbhi.2017.2731873). A.
59. **[59]** Antu PS et al. Statistically rigorous and interpretable radiomics for benign-malignant classification on the BUSI-WHU breast ultrasound dataset. *J Imaging Inform Med* 2026. [doi:10.1007/s10278-026-02295-2](https://doi.org/10.1007/s10278-026-02295-2). A.
60. **[60]** Gul P et al. Breast hamartoma with unusual imaging features (case report). *J Cancer Allied Spec* 2025;11:29-33. [doi:10.2478/jcas-2025-0005](https://doi.org/10.2478/jcas-2025-0005). A. Also **[63]** Ucar G. Lightweight attention mechanisms in breast ultrasound lesion segmentation: parameter cost, protocol choice, data leakage (preprint, not peer reviewed). [doi:10.21203/rs.3.rs-10657323/v1](https://doi.org/10.21203/rs.3.rs-10657323/v1). A (cited as [63]; abstract only).
61. **[61]** Barr RG et al. WFUMB guidelines and recommendations for clinical use of ultrasound elastography: part 2: breast. *Ultrasound Med Biol* 2015;41:1148-1160. [doi:10.1016/j.ultrasmedbio.2015.03.008](https://doi.org/10.1016/j.ultrasmedbio.2015.03.008). A.
