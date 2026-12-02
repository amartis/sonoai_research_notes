# Disease coverage study: ultrasound textbooks, everyday practice and dataset version 261023

- Date: 2026-12-01. Written by Claude (Fable 5.2) at the user's request.
- Question: the diagnostic ultrasound textbooks (Rumack; Kamaya) list far more diseases than
  dataset version 261023 labels. Does the difference come from how rare the diseases are, from
  how finely diseases are split, or from something else? How do the books and the dataset compare
  with everyday practice in hospitals and clinics?
- How: the public contents lists of the two books, two free society documents (saved, index:
  [disease-coverage-books-practice-papers/README.md](disease-coverage-books-practice-papers/README.md)),
  two practice studies, and the committed label records of 261023
  ([labels-261023.md](../../docs/labels-261023.md), all labels with counts;
  [label_taxonomy.yaml](../../configs/data/label_taxonomy.yaml), label to category and organ),
  read with code. No table under the data root was read and no image was opened.
- **The books were not downloaded.** Both are commercial textbooks with no free legal copy, and
  no unlicensed copy was looked for. So the book side rests on their contents lists only
  (Section 7, limits).
- **"Kamiya" is read as Kamaya** (Aya Kamaya, *Diagnostic Ultrasound: Abdomen and Pelvis*). No
  ultrasound textbook by an author spelled Kamiya was found. This is an assumption to confirm.
- Status: a study. It proposes, it decides nothing, and no doctor has checked it.

**Evidence marks** (labels of this study only):

- **[P]** primary document, its text read by me on 2026-12-01.
- **[S]** read through a web-fetch summary of the linked page, not by me directly.
- **[A]** my own assumption, count or estimate. Not a fact.
- **[M]** from memory, unverified.

## 1. Answer in short

1. **Both causes are real, and there is a third one: scope.**
   - **Scope** is the largest cause for Rumack: 28 of its 57 chapters are obstetric (16) or
     paediatric (12), and more cover physics, vessels, interventions and transplants [S].
     261023 has one `pregnancy` label and no paediatric, vessel or transplant labels.
   - **Splitting level** is the largest cause inside the organs 261023 does cover. The books split
     a finding by cause and tissue type; 261023 and everyday reports do not. Example: in Kamaya's
     liver list, about 13 of 35 entries are finer splits of something 261023 holds as one label,
     and 8 match a 261023 label one to one (Table 3) [A].
   - **Rarity** explains the rest of the tail. A reference book aims to be complete, not to
     follow frequency. In a screening population five findings carry most of the abnormal
     results (Table 4).
2. **Everyday practice is much closer to 261023 than to the books.** A Japanese screening manual
   allows about 11 report terms for the liver; Kamaya lists about 35 liver entries; 261023 has 9
   liver disease concepts (Table 2).
3. **261023 differs from practice in three ways.**
   - It names diagnoses (`hepatoma`, `renal_carcinoma`) where a first-line report names an
     appearance and a level of suspicion ("liver mass", "liver tumor", category 3 to 5).
   - Its mix is tilted towards serious disease: 12.6 `hepatoma` crops per `hepatic_cyst` crop,
     where practice sees more cysts and haemangiomas than cancers (Table 5).
   - It lacks some findings that are common in practice: enlarged spleen, pancreas findings,
     gallbladder adenomyomatosis, sludge, bile duct dilation, a liver mass of unknown type.

## 2. What the two books contain

**Rumack and Levine (eds.), *Diagnostic Ultrasound*, 6th edition, Elsevier 2023, 2 volumes**
[S, [publisher's contents list](https://shop.elsevier.com/books/diagnostic-ultrasound-2-volume-set/rumack/978-0-323-87795-4)].
Chapters are per organ or topic, so the contents list does not show how many diseases each holds.

Table 1. Chapters of Rumack's *Diagnostic Ultrasound* (6th edition) by part, and whether dataset
version 261023 has disease labels in that area. 57 chapters in total [S]; the last column is my
reading of the 261023 label list [A].

| Part | Chapters | Topics | 261023 disease labels in this area |
|---|---:|---|---|
| I Physics, bioeffects, contrast | 3 | not diseases | none (not applicable) |
| II Abdominal | 13 | liver, spleen, biliary tree and gallbladder, pancreas, gut, kidney and urinary tract, prostate, adrenal, retroperitoneum, hernias, peritoneum, biopsy, transplants | liver, gallbladder, kidney, bladder, prostate, stomach (one label), ascites; none for spleen, pancreas, adrenal, hernias, transplants |
| III Small parts, carotid and peripheral vessels | 11 | thyroid, other neck glands, breast, scrotum, muscles and joints (3), neck arteries, limb arteries and veins, dialysis access | thyroid (3), breast (3), knee bursa (1), spine (3); none for scrotum or vessels |
| IV Gynaecologic | 2 | uterus, adnexa | uterus and ovary (5) |
| V Obstetric | 16 | first trimester to placenta, fetal organ systems | one `pregnancy` label, no disease labels |
| VI Paediatric | 12 | brain, spine, chest, abdomen, pelvis, joints | none |

**Kamaya and Wong-You-Cheong, *Diagnostic Ultrasound: Abdomen and Pelvis*, 2nd edition, Elsevier
2021** [S, [publisher's contents list](https://shop.elsevier.com/books/diagnostic-ultrasound-abdomen-and-pelvis/kamaya/978-0-323-79402-2)].
One short chapter per diagnosis, so its contents list is a disease list: about 175 diagnosis
entries for the abdomen and pelvis alone, plus a section of differential diagnoses by appearance
("cystic liver lesion", "echogenic liver mass", "diffuse gallbladder wall thickening"). The counts
per organ are in Table 2. They are a reading of a flat list and are approximate [S, A].

## 3. What everyday practice records

Three kinds of source, from most to least constrained:

- **Screening and health checkups.** The Japanese *Manual for Abdominal Ultrasound in Cancer
  Screening and Health Checkups* (three Japanese societies; English version, 25 pages, saved)
  [P]. Target organs: liver, biliary tract, pancreas, kidneys, spleen and abdominal aorta; lower
  abdomen organs are optional. Each organ has a fixed list of image findings. Each finding maps
  to a cancer category (0 unassessable, 1 normal, 2 benign, 3 hard to tell, 4 possibly malignant,
  5 malignant), a plain report term and an action (A normal to D medical care needed). The report
  terms stop short of tissue type: categories 4 and 5 are reported as "tumor" and a category 3
  spot as "mass". I read the liver and gallbladder tables as pages and took the pancreas and
  kidney terms from the extracted text; the spleen table was not read.
- **Outpatient clinic.** Family physicians' requests at one academic hospital in Riyadh, scans of
  2019, n = 1,113 patients [S, AlSaif et al. 2022,
  [doi:10.7759/cureus.25580](https://doi.org/10.7759/cureus.25580)]. 71.2% had any abnormal
  finding. The whole findings table has 15 rows. Reasons for the request: abdominal pain 43.2%,
  suspected gallbladder or biliary disease 18.5%, abnormal liver blood tests 14.6%.
- **Hospital radiology.** The US practice parameter for abdominal ultrasound (American College of
  Radiology with three partner societies; current version on the college's site, saved) [P]
  lists 18 reasons to scan. Most are symptoms or questions (pain, jaundice, abnormal blood tests,
  search for the source of a fever, search for spread of a cancer, trauma). The per-organ
  instructions name generic abnormalities ("focal and diffuse abnormalities", "dilatation, wall
  thickening, intraluminal findings", "calculi, masses"), not a disease list.

Practice also uses fixed risk scales for a suspicious spot instead of a tissue diagnosis (liver,
thyroid, breast and ovary each have one) [M]. Kamaya's contents list itself includes chapters on
the liver and ovary scales [S].

**Not found:** a study that counts ultrasound findings for hospital inpatients or emergency
patients. The practice numbers below are a clinic and a health checkup only.

## 4. Splitting level: books, practice and 261023 side by side

261023 has 58 polygon labels of category disease; 51 were used at least once, 28 on at least 100
crops, 10 on at least 1,000 crops. Merging the steatosis grades and duplicates leaves about 50
disease concepts [A, counted from [labels-261023.md](../../docs/labels-261023.md)].

Table 2. Number of disease entries per organ in Kamaya's book, in practice-level sources and in
dataset version 261023. Kamaya: approximate counts from the contents list [S, A]. Screening
manual: report terms in the organ's table [P]. Riyadh: rows of the findings table of the
outpatient study (n = 1,113) [S]. 261023: disease concepts among the polygon labels, steatosis
grades counted once [A]. "-" means not covered by that source or not read.

| Organ | Kamaya entries | Screening manual report terms | Riyadh table rows | 261023 disease concepts | Common in practice, no 261023 label |
|---|---:|---:|---:|---:|---|
| Liver | about 35 | 11 | 6 | 9 (steatosis in 4 grades) | liver mass of unknown type (only `tumor`, any organ, 50 crops), enlarged liver, calcification, bile duct dilation inside the liver |
| Gallbladder and bile ducts | about 16 | 8 gallbladder, 5 bile duct | 3 | 6 (4 with polygons) | adenomyomatosis, sludge, bile duct dilation and stones, state after gallbladder removal |
| Kidney and urinary tract | about 30, plus about 8 for transplants | about 11 | 5 | 5 | benign solid mass (angiomyolipoma), cyst with solid parts, polycystic kidney, small or deformed kidney |
| Pancreas | about 11 | about 8 | 0 | 0 | every pancreas finding (mass, cyst, duct dilation, stone) |
| Spleen | 4 | - | 1 | 0 | enlarged spleen |
| Bladder | 6 | - | - | 3 | - |
| Prostate | 2 | - | - | 5 | enlargement has a choice label only (5 crops) |
| Uterus and ovary | about 33 | - | - | 5 | - |
| Adrenal, bowel, peritoneum and abdominal wall, scrotum | about 32 | - | - | 2 (`ascites`, `gastric_tumor`) | - |

Reading of Table 2:

- **Practice sits near 261023, not near the book.** For the liver, the screening manual's 11
  report terms are: liver mass, liver tumor, haemangioma, cyst, cystic tumor, calcification, bile
  duct stone or air, fatty liver, chronic liver disorder, bile duct dilation, abnormal vessel [P].
  261023 has: steatosis, cirrhosis, precirrhosis, hepatitis, hepatoma, cyst, stone, abscess,
  haemangioma.
- **In one place 261023 is finer than both.** Steatosis has four grades, and 26 sign labels
  (mostly liver and gallbladder signs) back the grading; the manual has one term "fatty liver"
  and Kamaya one chapter.
- **In a few places 261023 is coarser than practice.** `lung_disease_1` and `lung_disease_2` have
  no known meaning; `tumor` and `cyst` do not say which organ.

Table 3. Why Kamaya's liver list (about 35 entries) is longer than the 9 liver disease concepts of
dataset version 261023: each entry put in one group. The grouping is mine, from entry names only
[A]; the names are from the publisher's contents list [S].

| Group | Entries | Examples | Cause |
|---|---:|---|---|
| Same level as a 261023 label | 8 | steatosis, cirrhosis, fibrosis, acute hepatitis, simple cyst, haemangioma, liver cell cancer, bacterial abscess | none |
| Finer split of one 261023 label | about 13 | abscess by cause (amoebic, tiny multiple); cyst-like spots by type (bile duct malformations, bile collection, parasitic cyst, cystic tumor); solid masses by tissue (benign nodule types, spread from another cancer, lymphoma) | splitting level |
| Topic 261023 does not label | about 6 | blocked portal vein, blocked liver veins, gas in the portal vein, high portal pressure, artery bulge | scope, partly rarity |
| Not a disease, or a special setting | about 8 | two reporting scales, a shunt device, four transplant complications, an overview chapter | scope |

One caution on "finer split": several of the split-off types are not rare. Spread of another
cancer to the liver is common in hospital practice [M], and 261023 has no label for it. A spot
labelled `hepatoma` in 261023 may in truth be one of these [A].

## 5. Rarity: how often findings occur in practice

Table 4. Share of people with each finding in two practice studies. Riyadh: outpatients sent by
family physicians, n = 1,113, scans of 2019 [S,
[doi:10.7759/cureus.25580](https://doi.org/10.7759/cureus.25580)]. Tokyo: adults at a yearly
health checkup, n = 715, published 1991, abstract only [S,
[doi:10.1111/j.1440-1746.1991.tb01459.x](https://doi.org/10.1111/j.1440-1746.1991.tb01459.x)].
"-" means the study has no such row. No confidence intervals were reported.

| Finding | Riyadh outpatients (n = 1,113) | Tokyo health checkup (n = 715) |
|---|---:|---:|
| Fatty liver | 49.7% | 15.2% |
| Enlarged liver | 20.1% | - |
| Gallstones | 13.3% | 3.4% |
| Kidney cyst | 9.1% | 6.4% |
| Gallbladder polyp or raised spot | 3.6% | 7.8% |
| Focal liver spot, any | 6.4% | - |
| Liver haemangioma | 2.8% | 10 people (1.4%, my arithmetic), all the liver masses found |
| Liver cyst | 1.1% | 4.8% |
| Kidney stone | 2.1% | 2.0% |
| Kidney mass | 1.9% | - |
| Hydronephrosis (urine backed up in the kidney) | 1.8% | 0.1% |
| Enlarged spleen | 2.2% | 3.4% |
| Liver cirrhosis | - | 0.4% |

Reading of Table 4: a handful of findings carries almost everything. The Riyadh study needs 15
rows for all its findings, against about 175 entries in Kamaya's book for the same body region.
The two studies also disagree by a factor of three to four on the same finding (fatty liver 49.7%
against 15.2%), so the mix depends strongly on country, decade and who is sent for a scan.

Table 5. The disease mix of dataset version 261023 against practice, as ratios of two findings of
the same organ. 261023: crops with a polygon of that label [counts from
[labels-261023.md](../../docs/labels-261023.md)]; a crop is one image region, not one patient,
and the labeling projects were collected per disease, so these are not prevalences. Riyadh:
shares from Table 4.

| Pair | 261023 crops | 261023 ratio | Riyadh ratio |
|---|---|---:|---|
| `hepatoma` to `hepatic_cyst` | 1,679 to 133 | 12.6 | no cancer row; liver cyst 1.1%, haemangioma 2.8% |
| `hydronephrosis` to `nephrocystosis` (kidney cyst) | 1,303 to 366 | 3.6 | 0.2 (1.8% to 9.1%) |
| `renal_calculus` to `nephrocystosis` | 1,963 to 366 | 5.4 | 0.2 (2.1% to 9.1%) |
| `cholecystitis` to `gallbladder_stone` | 1,098 to 409 | 2.7 | no cholecystitis row; gallstones 13.3% |
| `hepatic_cirrhosis` to steatosis grades 1 to 3 | 1,805 to 10,035 | 0.18 | not reported; Tokyo 0.03 (0.4% to 15.2%) |

Reading of Table 5: 261023 holds many times more serious or acute disease, relative to the common
harmless findings, than a clinic sees. That is normal for a collected dataset (two of its 38
labeling projects are named for book images) and useful for training, but a test set with this
mix will not predict how a model behaves in a clinic. Also, 9 labels hold 82% and 20 labels hold
94% of all disease polygon crops (26,793 label and crop pairs, steatosis grade 0 left out), so
261023 has its own long tail.

## 6. What this suggests for the label set (proposals, nothing decided)

1. **Do not grow the label list towards the books.** The book-only entries are either tissue
   types that a single still image cannot settle, or settings 261023 does not hold (transplant,
   fetus, child, vessels).
2. **Consider a practice-style layer:** appearance (solid, cystic, stone, diffuse) plus level of
   suspicion, next to the diagnosis names. It matches what a first-line report says and avoids
   claiming a tissue diagnosis the image cannot prove.
3. **Close the practice-level gaps first if more labels are wanted:** enlarged spleen, pancreas
   findings, gallbladder adenomyomatosis and sludge, bile duct dilation, liver mass of unknown
   type or spread from another cancer, kidney benign solid mass.
4. **Report results against a practice-like mix**, not only the dataset's own mix.

These touch labels and metrics, so each needs the user's decision and a doctor's view before it
becomes a task.

## 7. Limits

- The books were not read, only their contents lists. Rumack's disease count per chapter is
  unknown. Kamaya's counts are approximate.
- Two practice studies, one country each, one from 1991 and known only by its abstract. No
  hospital inpatient or emergency data.
- The screening manual read is the English version (file dated 2019); the 2021 revision was not
  readable online. Its spleen table was not read.
- The mapping between 261023 labels and book or manual terms is by name. No doctor checked it.
  What `nephritis`, `hepatitis` and `hepatoma` mean in the source images is not confirmed.
- 261023 counts are crops per polygon label from the committed record of 2026-11-03, not patients.
