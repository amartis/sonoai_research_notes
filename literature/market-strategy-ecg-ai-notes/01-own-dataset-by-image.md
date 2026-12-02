# Note 01: the team's ultrasound dataset counted by image and body area, and what it gives an ECG plan

Part of the [market and strategy study for ECG AI next to ultrasound AI](../market-strategy-ecg-ai-study.md)
(whether and how the team adds ECG AI, staged plan for both), written 2026-12-01 by Claude (Fable 5.2).
ECG = electrocardiogram, the recording of the heart's electrical signal.

## 1. Source and method

- **Tables read.** With the user's ok of 2026-12-01 for this task, three tables of dataset version
  261023, plain style, were read in memory on machine01: the task-crop table (`taskcrops_df`,
  143,152 rows), the choice-label table (`flags_df`, 5,559,898 rows) and the polygon table
  (`polygons_df`, 984,908 rows). Read only. Nothing was written to the data root. No image was opened.
  Aggregates only below; counts under 5 are shown as <5.
- **Unit.** A labelling task is one image region shown in one labelling project. The committed label
  record ([labels-261023.md](../../../docs/labels-261023.md), counted 2026-11-03) counts tasks and
  calls them crops. This note counts **distinct images**: a task is tied to its image through the
  task-crop table.
- **Coverage.** 264,912 of 334,292 task-label pairs (79.2%) could be tied to an image. The other
  pairs belong to 31,544 tasks in 7 labelling projects that have no row in the task-crop table (the
  known gap of the committed records). They are counted separately in Section 4.
- **Grouping.** Each label name was put into one body area and one role (organ, disease present,
  sign, absence or normal grade, quality or workflow) by rules on the name, following the classifier
  column of the label record. The grouping is mine and was not checked by a doctor. Steatosis
  grade 0 counts as a normal grade, grades 1 to 3 as disease present.
- **Check against the records.** Totals match the version record: 29,468 images, 143,152 task-crop
  rows, 72 datasources, 225,016 choice pairs and 109,276 polygon pairs.

## 2. Images per body area

Table 1. Distinct images of dataset version 261023 that carry at least one label of a body area, by
role of the label (n = 29,468 images in 72 datasources; one image can count in several areas and
several roles; labels tied to an image only).

| Body area | Images with any label | Share of all images, % | With an organ label | With a disease-present label | With a sign label | With an absence or normal-grade label | Datasources, any label | Datasources, disease present |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Liver and bile ducts | 18,331 | 62.2 | 17,565 | 12,547 | 4,781 | 14,957 | 57 | 52 |
| Kidney | 11,131 | 37.8 | 11,131 | 3,887 | 0 | 10,666 | 50 | 42 |
| Other abdomen (stomach, intestine, spleen, pancreas, diaphragm, free fluid, vessels) | 6,994 | 23.7 | 6,948 | 141 | 0 | 0 | 37 | 11 |
| Gallbladder | 4,467 | 15.2 | 2,699 | 1,373 | 487 | 3,752 | 41 | 36 |
| Breast | 2,933 | 10.0 | 0 | 2,652 | 0 | 283 | 9 | 9 |
| Lung and pleura | 847 | 2.9 | 845 | 9 | 0 | 0 | 6 | 3 |
| Bladder | 483 | 1.6 | 477 | 331 | 0 | 68 | 8 | 4 |
| Uterus, ovary, pregnancy | 371 | 1.3 | 370 | 241 | 0 | 78 | 4 | 4 |
| Knee and spine | 162 | 0.5 | 162 | 147 | 0 | 26 | 4 | 4 |
| Any organ (generic cyst, tumour, parasite, skin tumour) | 123 | 0.4 | 0 | 123 | 0 | 0 | 4 | 4 |
| Prostate | 121 | 0.4 | 121 | 65 | 0 | 33 | 4 | 4 |
| Thyroid | 96 | 0.3 | 19 | 84 | 0 | 10 | 4 | 3 |
| **Heart** | **26** | **0.1** | 26 | 0 | 0 | 0 | 2 | 0 |

Across areas: 26,976 images (91.5%) carry at least one clinical label, 25,892 (87.9%) at least one
polygon, and 19,438 (66.0%) at least one disease-present label. 5,227 images carry a quality or
exclusion choice.

## 3. Key labels by distinct image

Table 2. Distinct images per label of dataset version 261023, by kind of label (polygon = drawn
outline; choice = per-image tick), and the number of datasources the label comes from
(n = 29,468 images; labels tied to an image only).

| Label | Images with a polygon | Images with a choice | Images with either | Datasources |
|---|---:|---:|---:|---:|
| Liver (organ) | 17,538 | 1,917 | 17,559 | 57 |
| Kidney (organ) | 11,089 | 548 | 11,131 | 50 |
| Stomach (organ) | 4,162 | 96 | 4,187 | 33 |
| Gallbladder (organ) | 2,617 | 820 | 2,699 | 39 |
| Spleen (organ) | 1,216 | 106 | 1,243 | 11 |
| Steatosis grade 0 | 6,387 | 927 | 6,831 | 54 |
| Steatosis grade 1 | 7,907 | 3,608 | 8,928 | 51 |
| Steatosis grade 2 | 1,746 | 1,383 | 2,179 | 29 |
| Steatosis grade 3 | 189 | 106 | 205 | 15 |
| Steatosis grades 1 to 3 together | - | - | 10,377 | 51 |
| Cirrhosis | 1,756 | 1,070 | 1,802 | 27 |
| Hepatitis | 450 | 367 | 781 | 24 |
| Hepatoma | 1,631 | 1,119 | 1,654 | 18 |
| Renal calculus | 1,946 | 46 | 1,950 | 24 |
| Nephritis | 1,783 | 112 | 1,794 | 35 |
| Hydronephrosis | 1,286 | 18 | 1,290 | 26 |
| Cholecystitis | 1,051 | 228 | 1,077 | 34 |
| Gallbladder stone | 353 | 148 | 363 | 16 |
| Breast tumour | 2,509 | <5 | 2,512 | 9 |
| Heart (organ) | 25 | 25 | 26 | 2 |

## 4. Labels that cannot be tied to an image

31,544 tasks in 7 labelling projects have labels and no row in the task-crop table. By body area
(tasks, of which with a disease-present label): liver and bile ducts 15,982 (6,938); quality or
workflow 15,541; uterus, ovary, pregnancy 1,267 (193); kidney 1,085 (659); gallbladder 920 (451);
other abdomen 902 (394); heart 436 (0); lung and pleura 373 (143); bladder 354 (256). These tasks
may add images or repeat images already counted; this cannot be told from the three tables.

## 5. Image size and concentration

- Image height: median 660 pixels (quartiles 480 and 924); width: median 720 pixels (quartiles 640
  and 1,024).
- Images per datasource: median 193. The largest datasource holds 11.2% of the images, the 5
  largest 33.1%, the 10 largest 50.0%, the 20 largest 73.2%. The last two figures equal those of the
  ultrasound study's note 01 ([own dataset position](../market-strategy-ultrasound-ai-notes/01-own-dataset-position.md),
  Section 5), read from the same table earlier the same day.

## 6. What this means for an ECG plan (my reading)

1. **The dataset is an abdomen dataset.** Liver, kidney, gallbladder and the other upper-abdomen
   organs cover almost all labelled images. The product of the ultrasound study (an abdominal
   ultrasound assistant) rests on 18,331 liver images from 57 datasources and 11,131 kidney images
   from 50 datasources.
2. **There is no heart data to build on.** 26 images carry a heart label, in 2 datasources, and no
   label names a heart disease. A further 436 tasks with a heart label cannot be tied to an image.
   So the dataset gives an ECG product no training data, no test data and no clinical link (an ECG
   model for heart muscle weakness is trained against heart ultrasound measurements, which the
   dataset does not hold).
3. **The link between the two fields is the buyer, not the data.** Clinics and health-check centres
   that scan the abdomen also record ECGs, and several machine makers build both device types.
4. **One shared disease area exists.** Fatty liver (10,377 images with steatosis grade 1 to 3) and
   kidney disease belong, with heart disease, to one group of linked conditions that payers now name
   together (heart, kidney and metabolic disease; Section 7 of the study). The dataset covers two
   of the three organs.
5. **Rights stay the open point.** The table read adds nothing on rights; the finding of the
   ultrasound study's note 01 (no record of origin, consent or licence in the dataset) stands.
