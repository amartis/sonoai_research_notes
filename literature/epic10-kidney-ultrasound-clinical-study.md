# Kidney diseases on B-mode ultrasound, ambiguity of the diagnosis and human reader performance: a literature study for epic 10 (kidney disease ultrasound diagnosis)

- Date: 2026-12-03. Written by a Claude Sonnet agent in an /assist session (theory mode, the
  research assistant session) at the user's request.
- For: research epic 10 (kidney disease ultrasound diagnosis). Its mission is **proposed, not
  accepted**: see [DEC-170 (epic 10 mission: kidney findings on ultrasound)](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md)
  and [DIS-097 (epic 10 mission discussion: data, reference standard, benchmark topics)](../discussions/DIS-097-epic10-kidney-ultrasound-diagnosis-mission-data-reference-standard-benchmark-topics.md).
  This study is background for that decision. It is the kidney counterpart of the epic 9
  study [epic9-breast-ultrasound-clinical-study.md](epic9-breast-ultrasound-clinical-study.md)
  and of the epic 5 study
  [epic5-liver-disease-continuum-label-ambiguity-study.md](epic5-liver-disease-continuum-label-ambiguity-study.md)
  (liver as a continuum; its Section 5.1 "four kinds of between" is reused in Section C.5).
- How: two lookups on 2026-12-03, both in Europe PMC (a free index of papers) by script.
  (1) An earlier lookup agent read about 60 abstracts on diagnoses, reader agreement and AI
  results; Section 9 marks them "E" and I did not read them again. (2) Five extra lookups by
  me (about 40 abstracts): area-based hydronephrosis indices; the meaning of "diffuse"
  parenchymal change and echogenicity grades; why hydronephrosis and parenchymal change occur
  together; mimics of stones and mild hydronephrosis; the hepatorenal comparison.
  **Abstracts were read, not full papers**, and no guideline (SFU, UTD, KDIGO, EAU, ACR) was
  read. A statement without a read source is marked "unverified". "Not found" means my
  searches turned up nothing, not that nothing exists. No paper was saved.
- No project table or image was read. The project numbers in this study are aggregates given
  to me for dataset version 261023 (computed on 2026-12-03, presence policy loose_v1, sample
  label index v2). No patient data is used.
- **Nothing is decided here.** Section 6 holds proposals only. This is background, not
  clinical advice; anything that sets ground truth needs a doctor's confirmation
  ([docs/medical/README.md](../../docs/medical/README.md)).

Terms and abbreviations. **B-mode**: the ordinary grey-scale ultrasound image.
**Echogenicity**: how bright a tissue looks. **Parenchyma (cortex, pyramids)**: the kidney
substance around the **collecting system** (pelvis and calyces, the urine-draining cavities).
**Hydronephrosis**: widening of the collecting system. **UPJO**: ureteropelvic junction
obstruction. **SFU**: Society for Fetal Urology; its hydronephrosis grade 0 to 4. **UTD**:
Urinary Tract Dilation, a 2014 consensus scheme (postnatal P0 to P3). **APD**: front-to-back
diameter of the renal pelvis. **CKD**: chronic kidney disease. **eGFR**: estimated
glomerular filtration rate (a blood-test measure of kidney function). **ADPKD**: dominant
polycystic kidney disease. **AML**: angiomyolipoma (benign fat-containing tumour). **RCC**:
renal cell carcinoma. **DMSA**: scan showing kidney scars. **VCUG**: bladder X-ray test for
reflux. **VUR**: urine flowing back to the kidney. **CT**: computed tomography. **Kappa**:
agreement beyond chance (0 = chance, 1 = perfect; 0.41 to 0.60 moderate, 0.61 to 0.80
substantial). **ICC**: intraclass correlation (agreement for measurements). **AUC**: area
under the receiver operating characteristic curve. **HI**: hydronephrosis index. **HRI**:
hepatorenal index (liver over right-kidney cortex brightness). **Reader**: the person who
reads or labels an image. **Datasource group**: the unit a split keeps whole.

## 0. Summary

1. **Five labels, five different questions.** Stone, hydronephrosis, cyst and carcinoma are
   focal findings; "diffuse" change (the project's `nephritis` label) is a texture finding
   with no border. The project has 3,606 crops with at least one finding: stone 1,903,
   `nephritis` 1,507, hydronephrosis 1,268, cyst 354, carcinoma 144 (Section A).
2. **Hydronephrosis has two ordered scales that readers apply poorly.** Fleiss kappa among 7
   readers on 243 infant studies was 0.344 for SFU and 0.421 for UTD; all 7 agreed on the UTD
   score in 19.3% [44]. Middle grades are worst: weighted kappa 0.064 to 0.346 for SFU grade
   3 and 0.223 to 0.400 for grade 1 in 292 fetal kidneys [23] (Table 3).
3. **The project's outlines allow a number papers already use.** The hydronephrosis index
   is kidney area minus dilated-system area, over kidney area; mean 89.3, 83.9, 73.0, 54.6 for
   SFU grade I to IV (1,207 kidneys) [2]. A fluid-to-kidney area ratio above 0.213 detected
   hydronephrosis with sensitivity 0.90 and specificity 0.80 against APD above 1.0 cm [6]
   (Section B.3).
4. **"Diffuse" change is non-specific.** In 109 biopsied patients appearance did not match
   disease type [12]; cortical echogenicity tracks scarring [12], [13], [55]. Grade scales
   differ between papers (0 to 2, 0 to 3, 1 to 3, 1 to 4) [14], [20], [16], [19]; no
   inter-observer kappa for the grade was found. No source for the Chinese reporting use of
   the word was found (Sections B.2, C.2).
5. **Co-occurrence is common.** 1,112 of 3,606 finding crops (31%) carry two or more
   findings; hydronephrosis with `nephritis` 741, with stone 480; `nephritis` with stone 430.
   Obstruction explains part of it [43], [4], [72] (Section C.5).
6. **Human benchmark.** Bedside stone detection in adults: sensitivity 70.2%, specificity
   75.4% against CT (5 studies, n = 1,773) [50]; bedside hydronephrosis in colic: 75.8% and
   55.2% (n = 303) [43]. For grades, one reader's label sets the ceiling (Section D).
7. **Kidney versus liver.** The kidney cortex is the reference for the liver steatosis ratio
   (hepatorenal index); papers exclude kidney disease from it, and no study measures the
   error when the kidney is diseased (Section E).

## A. Diseases and label sets

### A.1 What B-mode shows

Table 1 lists the project's five finding labels first, then other common conditions.

| Finding (project label) | What B-mode shows | Grading used in papers | Reference in papers | Source |
|---|---|---|---|---|
| Hydronephrosis (`hydronephrosis`) | Widened pelvis and calyces; thinner parenchyma when severe | SFU 0 to 4; UTD P0 to P3; adults: none, mild, moderate, severe | Reader's ultrasound call, CT, surgery, renogram | [9], [42], [43] |
| Stone (`renal_calculus`) | Echogenic focus with shadow behind it; colour Doppler twinkling in some | Size in mm | Non-contrast CT | [50], [51], [30] |
| Diffuse change (`nephritis`, named "diffuse" in the label set) | Brighter cortex, lost corticomedullary contrast, small or thin kidney; no border | Echogenicity grades relative to liver or spleen | eGFR, biopsy | [12], [14], [55] |
| Cyst (`nephrocystosis`) | Round, echo-free, thin wall, bright back wall | Bosniak I to IV (CT and MRI based) | Pathology, follow-up | [58], [54] |
| Carcinoma (`renal_carcinoma`) | Solid mass; small tumours overlap with fat-poor AML | None | Pathology | [59] |
| Not labelled: polycystic kidney | Large kidneys with many cysts | Age-dependent cyst-count criteria | Genetic test | [57] |
| Not labelled: infected blocked system, abscess | Debris in a dilated system; focal swelling | None | CT, DMSA (children) | [60], [33] |

Table 1. Kidney findings on B-mode. The first four rows are project labels; "diffuse" is the
label named `nephritis`. The "what B-mode shows" wording for cyst is general knowledge and
**unverified**. Unlabelled but common (project disease coverage study): angiomyolipoma, cyst
with solid parts, polycystic kidney, small or deformed kidney.

Notes. The SFU system rests on how the calyces, pelvis and parenchyma look [9]; the UTD
system adds pelvis APD, calyceal dilation, parenchymal thickness, ureter and bladder [42].
Both were made for children; adult "mild, moderate, severe" is a looser convention [43]. The
exact grade definitions were not read: **unverified**. Pooled stone sensitivity in 7
paediatric studies was 0.80 (0.70 to 0.87), but their quality was low [51]. A 1991 abstract
says later parenchymal changes "are nonspecific" and a biopsy may be needed [17]. Bosniak
grading (2019) is for CT and MRI [58], [54]; a plain B-mode label can only support "simple
cyst" with confidence (my reading, **unverified**). Fat-poor AML and RCC were separated with
AUC 0.96 (training) and 0.85 (test) in 194 patients [59], read earlier; they can look alike.

### A.2 Which label sets are used

| Study or setting | Label set | Reference for the label | Source |
|---|---|---|---|
| Smail 2020 (2,420 images; 673 patients) | SFU grade 0 to 4 | Radiologist | [62], read earlier |
| 2025 infant study (979 kidneys) | UTD classes | One expert | [64], read earlier |
| 2023 U-Net study (3,462 frames, 97 patients; 1,628 control frames) | Hydronephrosis detection (moderate or severe) | Nephrologist-confirmed | [69], read earlier |
| Salam 2025 (1,731 images, 4 urologists) | Kidney and fluid outlines; hydronephrosis from fluid-to-kidney ratio | Urologists' outlines | [7] |
| Kuo 2019 (4,505 images) and 2024 ResNet study (1,049 patients) | CKD by eGFR; stage G1 to G5 | Blood test (eGFR) | [65], [66], read earlier |

Table 2. Label sets of kidney ultrasound AI studies. Most are one organ, one question. I
found no study with the five finding labels of this project at once, and no multi-label
kidney ultrasound study (my search, not proof). Grade studies use one reader's label, so a
model cannot be more reliable than readers agree (Table 3). A paper's number needs a mapping
from the labelers to transfer to a project label (Section 7).

## B. Gradings and their use as ordered labels

### B.1 SFU and UTD grades for hydronephrosis

Both scales are ordered: SFU has five steps (0 to 4) [9]; UTD postnatal has four (P0 to P3)
[42]. The middle steps are the least reproducible (Table 3). In 265 children with urinary
infection, UTD had higher sensitivity and predictive values than SFU for reflux and scars
(VCUG and DMSA as reference) [25]. Links between a measure and an outcome, from abstracts:

- Surgery: in 81 children a parenchymal-to-pelvic area ratio on the first scan predicted
  pyeloplasty, and no child with SFU grade II had surgery [3]. The abstract gives the 1.6
  cut-off in two opposite directions (see Limits).
- Kidney function: in 379 children with UPJO, minimum parenchymal thickness, hydronephrosis
  volume over kidney volume and the other kidney's volume predicted impaired split function;
  AUC 0.778 (95% CI 0.715 to 0.842) in training, 0.925 (0.866 to 0.985) in validation [10].
- Kidney failure: in 60 boys with posterior urethral valves, each 1 cm2 more parenchymal area
  gave hazard ratio 0.64 (0.42 to 0.98) for end-stage kidney disease; the rate was 10 times
  higher below 12.4 cm2 [4].

### B.2 Cortical echogenicity and CKD stage

Cortical echogenicity is graded against the liver or spleen, but the scale is a convention
of each paper (Table 4).

| Study | Setting (n) | Grades used | What the grade was compared with | Source |
|---|---|---|---|---|
| Araujo 2008 | Biopsy patients (154) | 0 (less than liver or spleen), 1 (equal), 2 (greater) | Biopsy lesions | [14] |
| Araujo 2020 | Biopsy patients (112) | Same three steps; weights 1.17, 1, 0.69 | Biopsy, eGFR | [15] |
| Kasap 2006 | Children with raised echogenicity (121) | Grade I to III | Clinical diagnosis | [16] |
| Eze 2018 | HIV-positive adults (340) | 0 to 3 | HIV-associated kidney disease | [20] |
| Siddappa 2013 | CKD patients (60); fatty liver excluded | 1 to 4 | Serum creatinine (P = 0.004) | [19] |

Table 4. Echogenicity grade scales in 5 studies. The number and the meaning of steps
differ, so grade 2 in one study is not grade 2 in another.

What the grade means. In 207 biopsied patients echogenicity correlated weakly with sclerosis,
atrophy and fibrosis (r 0.28 to 0.35); severe chronic disease was found in 66% with cortex
brighter than liver against 30% otherwise [55], read earlier. In 94 patients the
spleen-to-kidney index had r of -0.47 with eGFR [56], read earlier.

**Inter-observer agreement for cortical echogenicity grade: not found.** Searches for a kappa
on echogenicity, cortical thickness or corticomedullary contrast returned only animal and
correlation studies; none was found for nephrocalcinosis or the extrarenal pelvis.

### B.3 Quantitative hydronephrosis indices from outlines (lookup 1)

Area-based ways to turn outlines into a number:

| Index | Definition | Reader agreement | Relation to grade or outcome | Source |
|---|---|---|---|---|
| Hydronephrosis index (HI), 2D | 100 x (kidney area minus dilated pelvis and calyces area) / kidney area; operators outline both in the maximal longitudinal view | "Objectivity 99.8%" (term not defined in the abstract); 60 hydronephrotic kidneys, 46 patients | Tracks change over time: 50% of kidneys improved, 28% worsened, 22% unchanged | [1] |
| Same HI against SFU grade | Same | not stated | Mean HI 89.3, 83.9, 73.0, 54.6 for SFU I, II, III, IV; 1,207 kidneys | [2] |
| Renal parenchymal area | Kidney area minus pelvicalyceal system area, in cm2 | "Excellent validity and low inter-observer variability" for a level-set outline method (no number in abstract) | Lower area linked to end-stage disease [4]; growth curves for infants [11] | [4], [5], [3] |
| Fluid-to-kidney area ratio | Dilated-system area over kidney area, by a deep network; cut-off 0.213; slope 0.213 per cm APD (R2 0.87) | Dice 0.92 (kidney), 0.83 (dilated system); sensitivity 0.90 and specificity 0.80 for hydronephrosis | Same ratio used in a 2025 framework with accuracy 94% (1,731 images) | [6], [7] |
| Volumetric HI (3D ultrasound) | Same idea in volumes | ICC 0.85 to 0.95 for most parameters; volumetric HI 0.75 (UTD P2) and 0.66 (UTD P3) | 48 studies, 47 children | [8] |

Table 5. Area-based hydronephrosis indices. HI and the fluid-to-kidney ratio are
complements (HI of 89.3 means about 10.7% of the kidney area is dilated system; my
arithmetic). Agreement numbers are from abstracts and test different things (outlining by
humans, outlining by software, 3D volumes).

Three points follow for this project.

1. The area of a hydronephrosis outline divided by the area of the kidney outline (present
   on 99.6% of finding crops) gives a number of the same kind as HI. Whether labelers
   outlined the dilated system only, or also surrounding parenchyma, is unknown (Section 7).
2. These indices are defined on a maximal longitudinal view [1]. The project has no view
   label, so a transverse crop would give a different ratio (my inference).
3. HI steps are large between SFU III and IV (73.0 to 54.6) and small between I and II
   (89.3 to 83.9) [2]; no spread is given. So it separates severe from mild better than
   adjacent mild grades.

## C. Ambiguity

### C.1 Do readers agree?

| Study (readers; n) | Metric | Result | Source |
|---|---|---|---|
| 7 readers; 243 infant studies | Fleiss kappa SFU / UTD | 0.344 (CI 0.330 to 0.359) / 0.421 (CI 0.404 to 0.438); all 7 agreed on UTD in 19.3% | [44], read earlier |
| 13 raters; 50 views | Krippendorff alpha SFU / UTD, two sessions | 0.842, 0.808 / 0.774, 0.679; middle grades poor | [45], read earlier |
| 4 radiologists; 180 kidneys | Cohen kappa; SFU vs UTD | SFU grades 2 to 3 fair to moderate; UTD P1 to P2 moderate to substantial; intra-observer SFU 0.64 to 0.88 | [46], read earlier |
| 5 raters; 60 infants | Kappa; APD ICC | Kappa 0.60 to 0.77; ICC 0.99; calyceal dilation main disagreement | [47], read earlier |
| 3 readers; 292 fetal kidneys | Weighted kappa | Overall 0.620 to 0.825; grade 1: 0.223 to 0.400; grade 3: 0.064 to 0.346 | [23] |
| 4 staff + 4 trainees; 50 children (99 renal units) | Cohen kappa by SFU grade | Staff: substantial for grade 0, moderate for grades 1, 2, 4, slight to fair for grade 3 | [22] |
| Cortical echogenicity grade | any | **not found** | Section B.2 |

Table 3. Agreement between readers for kidney ultrasound grades, from abstracts. Kappa types
differ (Fleiss, Cohen, weighted, Krippendorff alpha), and readers, images and case mix
differ, so the numbers are indicative, not pooled.

Reading the table. A measurement (APD, ICC 0.99 [47]) is reproduced; a grade that needs a
judgement (calyceal dilation, parenchymal look) is not. SFU grade 3 is weakest in three
studies [22], [23], [45]. Intra-reader agreement is much higher (kappa 0.873 to 0.945 [23];
0.56 to 0.89 for staff [22]): one reader is consistent, and readers differ from each other.

### C.2 What B-mode cannot separate

| Pair of conditions | Why they overlap | Source |
|---|---|---|
| Fat-poor AML or small RCC | Both are solid, similar echo; AUC 0.85 on the test set shows partial separation only | [59] |
| Many parenchymal diseases | No correlation between appearance and disease type in 109 biopsied patients [12]; the most marked changes were in proliferative glomerulonephritis, diabetic glomerulosclerosis and tubulointerstitial nephritis, but specific conditions could not be distinguished (55 patients) [13]; 51% of 60 patients had a normal scan [18] | [12], [13], [18] |
| Mild hydronephrosis or a parapelvic cyst | A cyst beside the pelvis looks like a dilated system on ultrasound and may need CT | [26], [28] |
| Hydronephrosis or dilated veins in the kidney | In portal hypertension, widened intrarenal veins mimic peripelvic cysts or hydronephrosis in grey scale; colour Doppler separates them | [27], [71] |
| Mild hydronephrosis or a full bladder | A distended bladder changes pelvis size; fetal HI was built to avoid over-calling hydronephrosis from this "transient effect" | [29], [47] |
| Infected blocked system or pyonephrosis | Review separates pus in an obstructed system from infected hydronephrosis, but the image alone is hard | [60] |
| Xanthogranulomatous pyelonephritis or massive hydronephrosis | Atypical cases mimic massive hydronephrosis with debris level | [33] |
| Stone or other echogenic focus | Colour Doppler twinkling is on only about 60% of stones; stone contrast in B-mode is the main cue | [30], [31] |

Table 6. Pairs that B-mode alone does not reliably separate, from the abstracts I read.
Several sources are case reports, so they show that the confusion exists, not how often.

Not found: sources for echogenic foci that are not stones (sinus fat, vessel-wall calcification,
calcified papillae; general knowledge, **unverified**) and for the extrarenal pelvis as a mimic
of mild hydronephrosis (my search returned only case reports of other conditions).

What "diffuse renal parenchymal disease" means (lookup 2). From the abstracts: raised cortical
echogenicity, loss of corticomedullary contrast, a small or thin kidney, prominent pyramids
[12], [14]. It is a description, not a diagnosis; a 1991 abstract calls the changes
"nonspecific" [17]. Among 121 children with raised echogenicity the commonest clinical
diagnosis was glomerulonephritis (32%), then urinary infection (21%), nephrotic syndrome
(20%), and structural problems such as reflux or UPJO (9%) [16]. So `nephritis` as an image
label would mean "looks like parenchymal disease", not the disease nephritis. **Use in
Chinese ultrasound reporting: no source found** (searches for "diffuse renal lesions" and
"chronic nephritis" in ultrasound reports). What the labelers meant is unknown (Section 7).

### C.3 How uncertain is the reference?

- Adult stone and hydronephrosis studies use CT [43], [50]. Grade studies (SFU, UTD, APD) use
  readers' calls [44], [45]; surgery and split function give an outside reference [3], [10].
- Echogenicity against biopsy correlates weakly (r 0.28 to 0.35 [55]; 13% of variance in
  animals [41], read earlier), so "brighter than liver" is a poor stand-in for disease.
- One stone study reports specificity 16.7% against CT [52], read earlier; the abstract does
  not say why.

### C.4 Operator dependence

- Middle SFU and UTD grades depend on image quality and technique (13 raters, 50 views [45]);
  calyceal dilation and bladder status caused most UTD disagreement [47]. Stone detection
  falls for small and ureteral stones and non-dilated systems [52].
- HI and parenchymal area are defined on the maximal longitudinal view [1]; an off-axis crop
  gives a different area (my inference). Gain and depth change brightness, so echogenicity
  is device-dependent (general knowledge, **unverified**); the reference organ must be in the
  frame [14].

### C.5 The four kinds of "between", mapped to kidney ultrasound

The epic 5 study's Section 5.1 (four kinds of "between A and B") is the frame; its tools
(Section 5.2) were not rechecked. Project counts are the aggregates for dataset version 261023.

| Kind of "between" | Kidney example | What a training target should say | Project evidence | Kidney source |
|---|---|---|---|---|
| 1. Between two neighbouring grades of one scale | SFU 2 / 3, UTD P1 / P2, echogenicity 1 / 2 | An order: a near miss costs less | The project has no grade, so it cannot be tested; the outline area ratio could give a continuous proxy (Section 6) | Grades are weakest in the middle [22], [23], [45]; a grade-aware model was within one grade in 94% to 97.6% of images [62], [63], read earlier |
| 2. Two diseases at once | Hydronephrosis with parenchymal change; stone with hydronephrosis; stone in a cyst kidney | Both positive (multi-label) | 1,112 of 3,606 finding crops (31%) carry two or more; pairs: hydronephrosis + `nephritis` 741, hydronephrosis + stone 480, `nephritis` + stone 430, cyst + stone 145, `nephritis` + carcinoma 86 | Obstruction links stone, dilation and parenchymal change [43], [4], [72]; no multi-label kidney source found |
| 3. The picture cannot tell two apart | Mild hydronephrosis or parapelvic cyst; fat-poor AML or RCC; stone or other bright focus | A set of candidate names or the parent class | `nephritis` has 319 of 1,507 crops (21%) contested by another labeling task of the same crop; stone 62 of 1,903 (3%); hydronephrosis 21 of 1,268 (2%) | Confusions documented [26], [27], [28], [59]; no method paper found |
| 4. Two readers name it differently | SFU grade 3, UTD P1 / P2, echogenicity | Both votes, kept | The contested counts above are exactly this: two labelings of one crop disagree | Variability measured [22], [23], [44], [45]; no kidney multi-reader training paper found |
| Selective prediction (abstain when unsure) | Refer small, non-dilated stones; grade 3 | A "refer" output | not applicable yet | No kidney abstention paper found |

Table 7. The four meanings of "between A and B" for kidney ultrasound, with the project's
aggregates. "No source found" means none turned up in my searches. A contested crop is one
where two labeling tasks disagree; it does not say which is right. The high share for
`nephritis` (21%) against stone (3%) fits the weak definition of "diffuse" (Section C.2).

Why the findings co-occur (lookup 3).

1. **A stone blocks urine, and the system widens**: ultrasound hydronephrosis is the sign
   used for obstruction in renal colic, graded against CT [43].
2. **Long blockage thins and scars the parenchyma.** SFU grading uses the parenchyma [9];
   low parenchymal area or thickness goes with worse function [4], [10]; severe
   hydronephrosis, cortical thinning and scars go with high-grade reflux in 406 children
   [24]. A 2026 paper states that obstructive nephropathy contributes to CKD, with fibrosis
   in mouse obstruction and in 30 human biopsies [72].
3. **Raised echogenicity follows scarring** [12], [13], [55]. I found **no abstract that
   links obstruction to raised cortical echogenicity directly**; the link goes through
   scarring (my inference). Infection in a blocked system gives pyonephrosis [60].
4. **Labeling habit (my guess, unverified):** `nephritis` may have been used for "this
   kidney looks abnormal". Only the labelers can say.

## D. Human performance

| Setting and source | n | Reference | Reader result | Notes |
|---|---|---|---|---|
| Hydronephrosis, adults with colic, emergency physician bedside [43] | 303 | CT | Sensitivity 75.8% (95% CI 69.5 to 81.4); specificity 55.2% (44.1 to 65.8) | read earlier |
| Stones, adults, bedside [50] | 5 studies, 1,773 | CT | Pooled sensitivity 70.2% (67.1 to 73.2), specificity 75.4% (72.5 to 78.2) | read earlier |
| Stones, 184 patients [52] | 184 | CT | Sensitivity 75.4%, specificity 16.7% | misses rise for small, mid and distal ureteral stones |
| CKD echogenicity vs biopsy [55] | 207 | Biopsy | r 0.28 to 0.35; severe chronic disease 66% vs 30% | read earlier |
| CKD, AI against nephrologists [65] | 4,505 images | eGFR | Accuracy 85.6% for eGFR below 60 vs nephrologists 60.3% to 80.1% | read earlier; one centre |
| SFU grade AI [62], [63]; UTD AI [64] | 2,420 images; 4,659 series; 979 kidneys | Radiologist label | 5-way accuracy 51% (94% within one grade); accuracy 82.0% (97.6% within one grade); accuracy 88.7% and 80.5%, weighted kappa 0.90 and 0.87 | internal tests only |

Table 8. Reader and AI performance in kidney ultrasound, from abstracts; settings differ.
Do not average across rows.

What a "human-level" claim has to beat. For hydronephrosis grades the reference is one
reader, so the ceiling is how well readers agree: kappa 0.34 to 0.42 across seven readers
[44], weighted kappa 0.06 to 0.40 in the weak grades [23]. A model that matches one reader
can still disagree with the next. For stone the reference is CT and the bedside reader
reaches sensitivity about 70% to 76% [50], [52]. For CKD, a model beat nephrologists on eGFR
labels (stage G1 AUC 0.781 against 0.506 for senior physicians in one study [66]), but eGFR
is a blood test the reader does not see. A fair comparison uses the same images, states the
reference and reports paired differences with confidence intervals (see
[docs/writing.md](../../docs/writing.md), section on numbers and statistics).

## E. What differs from liver, gallbladder and breast ultrasound

| Aspect | Kidney | Liver or gallbladder (epic 5 study) | Breast (epic 9 study) | Source |
|---|---|---|---|---|
| Reference | Often outside the image: CT, surgery, eGFR, biopsy | Often none in project labels | Biopsy or follow-up | [43], [4], [55] |
| Role as reference organ | The kidney cortex is the comparison for the liver | Liver is compared against kidney | Not applicable | [38] |

Table 9. Differences for ML between kidney, liver and breast B-mode; epic 5 and epic 9
columns are from those studies, not rechecked.

**The hepatorenal comparison (lookup 5).** The hepatorenal index is liver brightness over
right-kidney cortex brightness; normal 0.8 to 1.2, above 1.4 to 1.5 suggesting steatosis,
above 2.0 significant fatty infiltration [38]. It assumes a normal kidney cortex. I found
**no paper that measures the error of the index when the kidney is diseased**; the evidence
is indirect.

- Index-building studies exclude kidney disease ("patients with renal disease" in a
  101-patient biopsy series [34]; "no history of kidney disease" in 52 volunteers [35]); a
  kidney-grading study of 60 CKD patients excluded fatty liver [19]. Each field excludes the
  other organ's disease, which suggests the comparison is not trusted when both are present
  (my reading).
- Kidney brightness changes with disease: severe chronic disease in 66% with cortex brighter
  than liver against 30% otherwise [55]. A brighter kidney lowers the ratio and can hide
  steatosis (my inference from the definition).
- A review abstract on NASH with CKD says the index threshold was higher with CKD [36] (weak).
  Renal backscatter changed with position in 134 adults: cut-offs 2.24 +/- 0.20 (mid pole)
  and 1.08 +/- 0.16 (upper pole) [37]. Kidney grades are made against liver or spleen [14],
  [15], so liver steatosis can bias the kidney grade the other way (my inference).

For epic 6 (hepatic steatosis), this suggests keeping a "kidney abnormal" flag next to any
hepatorenal ratio. It is a note, not a decision.

## 5. Training tools in short (see C.5)

Kind 1 (ordered grades): the area ratio of Section B.3 is a continuous target needing no
grade labels. Kind 2: multi-label fits the co-occurrence. Kinds 3 and 4: contested crops are
raw material for "keep both votes" methods; the tools come from the epic 5 study, not rechecked.

## 6. Proposals for epic 10 (nothing decided)

1. **Multi-label output**: five independent finding outputs per crop (Table 7).
2. **Test the area ratio**: for hydronephrosis crops, finding-outline area over kidney-outline
   area, compared with HI by SFU grade [2] and the 0.213 cut-off [6]; needs the labelers to
   say what their outline covers (Section 7).
3. **Treat `nephritis` as "diffuse parenchymal change"**, not as a disease, until labelers
   say what it meant; do not compare it with nephritis papers.
4. **Keep contested crops as a separate group** (319 `nephritis`, 62 stone, 21
   hydronephrosis) and report with and without them.
5. **Candidate-set targets** for the pairs in Table 6, if labelers' classes can be mapped.
6. **State what the labels cannot answer**: no grade, side, view, age, patient or
   examination key, so no grade-level claim.
7. **Split by datasource group** (40 groups, the top three hold 66%); report their share.
8. **Reader benchmark** only on a set with SFU, UTD or CT references (Section D).
9. **Keep a kidney-abnormal flag for epic 6** when the hepatorenal ratio is used (Section E).

## 7. Questions to ask before label design

**For the labelers of the kidney finding projects**

1. What did you outline for hydronephrosis: the dilated system only, or the whole enlarged
   kidney? Was a kidney with a stone and a dilated system outlined twice?
2. What did you mean by `nephritis` (the "diffuse" label): raised brightness, small kidney,
   lost corticomedullary contrast, a report diagnosis, or "any abnormal kidney"?
3. Which crops come from longitudinal and which from transverse views?

**For a radiologist or nephrologist**

1. Which of the five labels can be judged from one still, and which need Doppler, a sweep or
   a second view? Is "diffuse parenchymal change" a usable class, on which echogenicity scale?
2. When are hydronephrosis and parenchymal change one process, and when two? How do you tell
   mild hydronephrosis from an extrarenal pelvis or a parapelvic cyst on a still?

## 8. Limits

- Abstracts only. No guideline (SFU, UTD, ACR, KDIGO, EAU, AUA) was read, so grade
  definitions are as abstracts state them. The earlier lookup's rows were not re-read by me.
- The abstract of Rodriguez 2001 [3] gives the 1.6 cut-off direction in two opposite ways.
  Case reports [26], [27], [28], [71] show that a confusion exists, not how often. The
  hepatorenal conclusions are indirect; the review abstract [36] is weak.
- Not found: inter-observer kappa for echogenicity grade, cortical thickness, extrarenal pelvis
  and nephrocalcinosis; the Chinese reporting use of "diffuse" or "nephritis"; a source for
  non-stone echogenic foci and for the extrarenal pelvis as mimic; a kidney multi-label,
  candidate-set or abstention paper; an abstract linking obstruction to raised cortical
  echogenicity directly. NEJM stone-trial numbers [70] were not read; I give none.
- Most AI results are internal, single-centre, one reader's label. The corpus is my choice,
  not a systematic review. Project labels may be single-image judgements with no reference.

## 9. Sources

Each entry: its number in bold (the number cited in the text), then reference. Journal names are as the index record shows them, except some entries marked E, where I inferred the journal from the DOI prefix and did not check it (**unverified**). Read: A =
abstract read by me on 2026-12-03 in Europe PMC; E = abstract read by the earlier lookup
agent the same day (not rechecked); all matched on title, authors, journal and year.

1. **[1]** Shapiro SR et al. Hydronephrosis index: a new method to track patients with hydronephrosis quantitatively. *Urology* 2008. [doi:10.1016/j.urology.2008.02.007](https://doi.org/10.1016/j.urology.2008.02.007). A.
2. **[2]** Venkatesan K et al. Correlation of hydronephrosis index to Society of Fetal Urology hydronephrosis scale. *Adv Urol* 2009. [doi:10.1155/2009/960490](https://doi.org/10.1155/2009/960490). A.
3. **[3]** Rodriguez LV et al. Evaluation of sonographic renal parenchymal area in the management of hydronephrosis. *J Urol* 2001. [doi:10.1097/00005392-200102000-00066](https://doi.org/10.1097/00005392-200102000-00066). A.
4. **[4]** Pulido JE et al. Renal parenchymal area and risk of ESRD in boys with posterior urethral valves. *Clin J Am Soc Nephrol* 2014. [doi:10.2215/cjn.08700813](https://doi.org/10.2215/cjn.08700813). A.
5. **[5]** Wang H et al. Segmentation of renal parenchymal area from ultrasound images using level set evolution. *EMBC* 2014. [doi:10.1109/embc.2014.6944674](https://doi.org/10.1109/embc.2014.6944674). A.
6. **[6]** Lin Y et al. Evaluation of pediatric hydronephrosis using deep learning quantification of fluid-to-kidney-area ratio by ultrasonography. *Abdom Radiol* 2021. [doi:10.1007/s00261-021-03201-w](https://doi.org/10.1007/s00261-021-03201-w). A.
7. **[7]** Salam A et al. Hybrid neural networks for precise hydronephrosis classification using deep learning. *Urology* 2025. [doi:10.1016/j.urology.2025.08.005](https://doi.org/10.1016/j.urology.2025.08.005). A.
8. **[8]** Morales-Tisnes T et al. 3D ultrasound volume quantification for pediatric urinary tract dilation: a semi-automated segmentation software inter-rater analysis. *Pediatr Radiol* 2025. [doi:10.1007/s00247-024-06132-y](https://doi.org/10.1007/s00247-024-06132-y). A.
9. **[9]** Fernbach SK et al. Ultrasound grading of hydronephrosis: introduction to the system used by the Society for Fetal Urology. *Pediatr Radiol* 1993. [doi:10.1007/bf02012459](https://doi.org/10.1007/bf02012459). A.
10. **[10]** Li Y et al. Clinical prediction modeling of baseline differential renal function based on ultrasound in congenital unilateral ureteropelvic junction obstruction. *J Pediatr Urol* 2026. [doi:10.1016/j.jpurol.2026.105875](https://doi.org/10.1016/j.jpurol.2026.105875). A.
11. **[11]** Fischer K et al. Renal parenchymal area growth curves for children 0 to 10 months old. *J Urol* 2016. [doi:10.1016/j.juro.2015.08.097](https://doi.org/10.1016/j.juro.2015.08.097). A.
12. **[22]** Keays MA et al. Reliability assessment of Society for Fetal Urology ultrasound grading system for hydronephrosis. *J Urol* 2008. [doi:10.1016/j.juro.2008.03.107](https://doi.org/10.1016/j.juro.2008.03.107). A.
13. **[23]** Cho HY et al. Reliability of Society of Fetal Urology and Onen grading system in fetal hydronephrosis. *Obstet Gynecol Sci* 2019. [doi:10.5468/ogs.2019.62.2.87](https://doi.org/10.5468/ogs.2019.62.2.87). A (also E).
14. **[24]** Aljibali AS. Predictive value of ultrasound findings for high-grade vesicoureteral reflux in children. *Front Pediatr* 2026. [doi:10.3389/fped.2026.1932063](https://doi.org/10.3389/fped.2026.1932063). A.
15. **[25]** Dogan GM et al. Comparison of UTD and SFU systems in the detection of vesicoureteral reflux and renal scar. *Pol J Radiol* 2021. [doi:10.5114/pjr.2021.107609](https://doi.org/10.5114/pjr.2021.107609). A.
17. **[42]** UTD (Urinary Tract Dilation) consensus classification, 2014. *J Pediatr Urol*. [doi:10.1016/j.jpurol.2014.10.002](https://doi.org/10.1016/j.jpurol.2014.10.002). E (abstract partial; authors and title not recorded).
18. **[44]** Seven-reader SFU and UTD agreement study of 243 infant studies. *J Urol*. [doi:10.1097/ju.0000000000000026](https://doi.org/10.1097/ju.0000000000000026). E (authors and year not recorded).
19. **[45]** Thirteen-rater SFU and UTD reliability study. *J Pediatr Urol* 2016. [doi:10.1016/j.jpurol.2016.09.005](https://doi.org/10.1016/j.jpurol.2016.09.005). E.
20. **[46]** Four-radiologist SFU against UTD comparison. *Pediatr Radiol* 2016. [doi:10.1007/s00247-016-3721-9](https://doi.org/10.1007/s00247-016-3721-9). E.
21. **[47]** Five-rater UTD reliability in 60 infants. *Pediatr Radiol* 2018. [doi:10.1007/s00247-018-4173-1](https://doi.org/10.1007/s00247-018-4173-1). E.
23. **[29]** Leung VY et al. Hydronephrosis index: a better physiological reference in antenatal ultrasound for assessment of fetal hydronephrosis. *J Pediatr* 2009. [doi:10.1016/j.jpeds.2008.06.032](https://doi.org/10.1016/j.jpeds.2008.06.032). A.
24. **[12]** Hricak H et al. Renal parenchymal disease: sonographic-histologic correlation. *Radiology* 1982. [doi:10.1148/radiology.144.1.7089245](https://doi.org/10.1148/radiology.144.1.7089245). A.
25. **[13]** Page JE et al. Ultrasound findings in renal parenchymal disease: comparison with histological appearances. *Clin Radiol* 1994. [doi:10.1016/s0009-9260(05)82877-6](https://doi.org/10.1016/s0009-9260(05)82877-6). A.
26. **[14]** Araujo NC et al. Renal parenchymal disease: histopathologic-sonographic correlation. *Rev Assoc Med Bras* 2008. [doi:10.1590/s0104-42302008000100020](https://doi.org/10.1590/s0104-42302008000100020). A.
27. **[15]** Araujo NC et al. Sonographically determined kidney measurements are better able to predict histological changes and a low CKD-EPI eGFR when weighted towards cortical echogenicity. *BMC Nephrol* 2020. [doi:10.1186/s12882-020-01789-7](https://doi.org/10.1186/s12882-020-01789-7). A.
28. **[16]** Kasap B et al. Relationship of increased renal cortical echogenicity with clinical and laboratory findings in pediatric renal disease. *J Clin Ultrasound* 2006. [doi:10.1002/jcu.20243](https://doi.org/10.1002/jcu.20243). A.
29. **[17]** Huntington DK et al. Sonographic manifestations of medical renal disease. 1991. No DOI in the index record. A.
30. **[18]** Patel PJ. Renal parenchymal disease: histopathologic-sonographic correlation. 1986. [doi:10.1159/000281220](https://doi.org/10.1159/000281220). A.
31. **[19]** Siddappa JK et al. Correlation of ultrasonographic parameters with serum creatinine in chronic kidney disease. *J Clin Imaging Sci* 2013. [doi:10.4103/2156-7514.114809](https://doi.org/10.4103/2156-7514.114809). A.
32. **[20]** Eze CU et al. Sonographic evaluation of kidney echogenicity and morphology among HIV sero-positive adults. *J Ultrasound* 2018. [doi:10.1007/s40477-017-0279-9](https://doi.org/10.1007/s40477-017-0279-9). A.
34. **[41]** Banzato T et al. Relationship of diagnostic accuracy of renal cortical echogenicity with renal histopathology in dogs and cats. *BMC Vet Res* 2017. [doi:10.1186/s12917-016-0941-z](https://doi.org/10.1186/s12917-016-0941-z). E (animals).
35. **[55]** CKD cortical echogenicity against biopsy, 207 patients. *Kidney Int* 2005. [doi:10.1111/j.1523-1755.2005.00230.x](https://doi.org/10.1111/j.1523-1755.2005.00230.x). E.
36. **[56]** Splenorenal index against eGFR, 94 patients. *Ultrasound Q*. [doi:10.1097/ruq.0000000000000646](https://doi.org/10.1097/ruq.0000000000000646). E.
37. **[72]** Wei J et al. Interferon regulatory factor 5 in myeloid cells promotes obstructive nephropathy-induced renal fibrosis in vivo. *JCI Insight* 2026. [doi:10.1172/jci.insight.201877](https://doi.org/10.1172/jci.insight.201877). A (mouse and 30 human biopsies).
38. **[26]** Koratala A, Alquadan KF. Parapelvic cysts mimicking hydronephrosis. *Clin Case Rep* 2018. [doi:10.1002/ccr3.1431](https://doi.org/10.1002/ccr3.1431). A (case report).
39. **[27]** Koratala A et al. Point-of-care renal ultrasound: interpret with care. *Clin Case Rep* 2019. [doi:10.1002/ccr3.1934](https://doi.org/10.1002/ccr3.1934). A (case report).
40. **[28]** Santiana L, Samsudin AM. A rare case of parapelvic cyst. *Radiol Case Rep* 2024. [doi:10.1016/j.radcr.2023.10.025](https://doi.org/10.1016/j.radcr.2023.10.025). A (case report).
41. **[71]** Erden A et al. Intrarenal varices in portal hypertension: demonstration by color Doppler imaging. *Abdom Imaging* 1996. [doi:10.1007/s002619900124](https://doi.org/10.1007/s002619900124). A (case report).
42. **[30]** Simon JC et al. Evidence of microbubbles on kidney stones in humans. *Ultrasound Med Biol* 2020. [doi:10.1016/j.ultrasmedbio.2020.02.010](https://doi.org/10.1016/j.ultrasmedbio.2020.02.010). A (8 patients).
43. **[31]** Cunitz BW et al. Quantification of renal stone contrast with ultrasound in human subjects. *J Endourol* 2017. [doi:10.1089/end.2017.0404](https://doi.org/10.1089/end.2017.0404). A.
45. **[33]** Hartman DS et al. Xanthogranulomatous pyelonephritis: sonographic-pathologic correlation of 16 cases. *J Ultrasound Med* 1984. [doi:10.7863/jum.1984.3.11.481](https://doi.org/10.7863/jum.1984.3.11.481). A.
46. **[60]** Latcu S et al. Pyonephrosis: a narrative review. *Diagnostics* 2026. [doi:10.3390/diagnostics16203334](https://doi.org/10.3390/diagnostics16203334). A (also E).
47. **[34]** Marshall RH et al. Hepatorenal index as an accurate, simple, and effective tool in screening for steatosis. *AJR* 2012. [doi:10.2214/ajr.11.6677](https://doi.org/10.2214/ajr.11.6677). A (excluded renal disease).
48. **[35]** Tran BV et al. Reliability of ultrasound hepatorenal index and MRI proton density fat fraction techniques in the diagnosis of hepatic steatosis. *PLoS One* 2021. [doi:10.1371/journal.pone.0255768](https://doi.org/10.1371/journal.pone.0255768). A.
49. **[36]** Hukhlina O et al. Peculiarities of the clinical course of non-alcoholic steatohepatitis against the background of chronic kidney disease of stage I-III. 2017. No DOI in the index record. A (weak).
50. **[37]** Gao J et al. The effect of backscatter anisotropy in assessing hepatic steatosis using ultrasound hepatorenal index. *J Ultrasound Med* 2025. [doi:10.1002/jum.16669](https://doi.org/10.1002/jum.16669). A.
51. **[38]** Daum N et al. Ultrasound-based hepatorenal index (HRI): measurement principles, normal values, and clinical application. 2026. [doi:10.1055/a-2813-2022](https://doi.org/10.1055/a-2813-2022). A.
52. **[43]** Hydronephrosis by emergency bedside ultrasound against CT in adults with colic, n = 303. *Sultan Qaboos Univ Med J*. [doi:10.18295/squmj.9.2021.130](https://doi.org/10.18295/squmj.9.2021.130). E.
54. **[50]** Bedside ultrasound for stones, meta-analysis. *Acad Emerg Med*. [doi:10.1111/acem.13388](https://doi.org/10.1111/acem.13388). E.
55. **[51]** Ultrasound for stones in children, meta-analysis. [PMC6942918](https://pmc.ncbi.nlm.nih.gov/articles/PMC6942918/). E.
56. **[52]** Ultrasound for stones in 184 patients. *Res Rep Urol*. [doi:10.2147/rru.s178902](https://doi.org/10.2147/rru.s178902). E.
58. **[54]** CEUS Bosniak agreement, 6 raters, 103 masses. *Insights Imaging* 2024. [doi:10.1186/s13244-024-01858-7](https://doi.org/10.1186/s13244-024-01858-7). E.
59. **[57]** ADPKD ultrasound criteria. *Clin Kidney J*. [doi:10.1093/ckj/sfaf187](https://doi.org/10.1093/ckj/sfaf187). E.
60. **[58]** Bosniak classification of cystic renal masses, version 2019. *Radiology* 2019. [doi:10.1148/radiol.2019182646](https://doi.org/10.1148/radiol.2019182646). E.
61. **[59]** Zhang L et al. Ultrasound image-based deep features and radiomics for the discrimination of small fat-poor angiomyolipoma and small renal cell carcinoma. *Ultrasound Med Biol* 2023. [doi:10.1016/j.ultrasmedbio.2022.10.009](https://doi.org/10.1016/j.ultrasmedbio.2022.10.009). A and E.
63. **[62]** Smail 2020, SFU grade by deep learning. *Front Pediatr*. [doi:10.3389/fped.2020.00001](https://doi.org/10.3389/fped.2020.00001). E.
64. **[63]** 2023 VGG16 SFU grade study. *J Pediatr Urol*. [doi:10.1016/j.jpurol.2023.05.014](https://doi.org/10.1016/j.jpurol.2023.05.014). E.
65. **[64]** 2025 UTD class study, 979 kidneys. *Pediatr Radiol*. [doi:10.1007/s00247-025-06311-5](https://doi.org/10.1007/s00247-025-06311-5). E.
66. **[65]** Kuo 2019, eGFR from kidney ultrasound by deep learning. *npj Digit Med*. [doi:10.1038/s41746-019-0104-2](https://doi.org/10.1038/s41746-019-0104-2). E.
67. **[66]** 2024 ResNet34 plus texture CKD stage study. *Nephrology*. [doi:10.1111/nep.14376](https://doi.org/10.1111/nep.14376). E.
69. **[69]** 2023 U-Net hydronephrosis detection study. *Ultrasound Med Biol*. [doi:10.1016/j.ultrasmedbio.2022.10.001](https://doi.org/10.1016/j.ultrasmedbio.2022.10.001). E.
70. **[70]** Stone imaging trial, n = 2,759. *N Engl J Med*. [doi:10.1056/nejmoa1404446](https://doi.org/10.1056/nejmoa1404446). E; abstract says accuracy did not differ; no numbers used here.
