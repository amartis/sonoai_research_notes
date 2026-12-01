# Note 01: what the team's dataset can and cannot support commercially

Part of the [market and strategy study](../market-strategy-ultrasound-ai-study.md) (ultrasound AI
market, staged plan from dataset to sales), written 2026-12-01 by Claude (Fable 5.2).

Source of every count here: the committed aggregate records of dataset version 261023, namely
[labels-261023.md](../../../docs/labels-261023.md) (all labels with counts, read from the label
tables in memory on 2026-11-03) and the [version record](../../datasets/261023/README.md). **No
table and no image was opened for this note.** Aggregates only. "Crops" means crops that carry the
label at least once. Commercial readings are my assumptions.

## 1. Size and shape

- 29,468 images from 72 datasources; 143,152 task-crop rows; 38 labelling projects.
- 260 label rows: 114 polygon labels (102 used) and 146 per-image choice labels (139 used).
- For comparison, an open ultrasound set of 4.5 million images was published with the EchoCare
  foundation model in 2025 ([arXiv 2509.11752](https://arxiv.org/abs/2509.11752), read in the
  downloaded copy), and one data broker lists more than 60 million imaging records (search
  summary). The team's set is about 0.7% of the open set by image count (my arithmetic:
  29,468 / 4,500,000).

Reading: the dataset is small by 2026 standards and deep in labels. Its value is the label layer
(outlines, grades, signs, absence labels, quality labels) on abdominal images.

## 2. Label volume by product use

Table 1. Polygon labels of dataset version 261023 grouped by the product layer they would feed
(layers as named in Section 7 of the study: find and check, grade, flag).

| Product layer | Labels and crops | Enough for a first model? (my view) |
|---|---|---|
| Find and check: organ recognition | liver 18,028; kidney 11,352; hepatic duct 8,582; stomach 4,195; intestine 3,068; hepatic blood duct 2,997; gallbladder 2,762; portal vein 2,431; hepatic vascular branch 1,706; spleen 1,226; diaphragm 1,048; lung 843; bladder 598; uterus 551 | Yes for liver, kidney, gallbladder, vessels, spleen. Pancreas (82) and aorta (no label) are gaps against the Japanese screening organ list |
| Find and check: image quality | ultrasound area 5,904; weak signal area 575; choice labels such as low resolution 5,536, anatomy unclear 3,124, not ultrasound 2,769, coarse 1,737, bad image quality 1,525, cropped 1,002 | Yes |
| Grade: liver fat | steatosis grade 0: 6,436; grade 1: 8,030; grade 2: 1,803; grade 3: 202 (polygons). Per-image choices: 3,021; 7,621; 2,153; 630; unknown 2,602 | Yes for grades 0 to 2; grade 3 needs more data |
| Grade: supporting signs | coarse liver surface 1,769; geographic background 1,604; narrowed hepatic vessels 1,543; smooth surface 1,269; blunt edge 402; attenuation 330; diaphragm clear 303, unclear 258, unseen 79; hepatorenal contrast choices 3,278 to 6,259 | Yes for the larger ones; a rare asset |
| Grade: other diffuse liver disease | cirrhosis 1,805; hepatitis 501; pre-cirrhosis 215 | Cirrhosis yes; the others thin |
| Flag: liver focal | hepatoma 1,679; hepatic stone 301; hemangioma 236; liver ascites 145; cyst 133 | Hepatoma for research; others thin |
| Flag: kidney | renal calculus 1,963; nephritis 1,849; hydronephrosis 1,303; cyst disease 366; carcinoma 152; absence labels 8,218 to 10,295 per disease | Yes for stone and hydronephrosis |
| Flag: gallbladder | cholecystitis 1,098; stone 409; polyp 287; tumour 140; absence labels 819 to 2,676 | Cholecystitis yes; others thin |
| Outside the wedge | breast tumour 2,509; cystitis 392; uterus, ovary, thyroid, prostate, knee, spine, lung disease labels mostly under 200 | Breast only, and that market is crowded |

Two strengths that are easy to miss:

- **Absence labels.** Thousands of images are marked as checked and free of a named disease. Many
  public sets have only positives. Negatives decide specificity, which buyers ask about first.
- **Sign labels.** They allow output that names what was seen. This helps acceptance by doctors and
  is a product difference from a bare score.

## 3. Gaps against what regulators and buyers ask

Table 2. Evidence a regulator or buyer expects, and what is known about the dataset on each point.

| Expected | Known from the committed records | Gap |
|---|---|---|
| Right to use each image commercially (consent, contract, licence) | Not recorded in the records I read. Two labelling projects are named for book images. The project also holds public and scraped sets | **Unknown; decides everything.** Audit per datasource |
| Outside reference standard (MRI-PDFF or biopsy for fat; pathology or follow-up for lesions) | Labels are readers' judgements; a labelling quality record exists | New paired data needed at a partner site |
| Patient-level split and independence | Splits are made by datasource group | Good practice already |
| Performance by device maker, site, sex, age, body size | Not known to me whether these are recorded | Check; capture in all new data |
| Video clips, since guidance works on live video | Still images | Capture clips in new data |
| Two or more readers per case with agreement figures | Agreement measures exist for parts (see the labelling quality record) | Extend to the test sets used for claims |
| Data from the country of sale (India asks for this; others prefer it) | Not known | Plan partner sites per target country |

## 4. What follows for the options in the study

- **Option A (license the dataset)**: blocked until rights are known, and weak on scale. A labelled,
  rights-clean subset could still be sold as a benchmark or tuning set, as a side line.
- **Option B (component for device makers)** and **C (own product)**: the present data can train
  the first models. It cannot alone carry a regulatory claim. Stage 1 and 2 of the plan must add
  contracted data with reference standards.
- **[DEC-143](../../decisions/DEC-143-public-sets-no-licence-usable.md)** (the project rule that public sets with no licence stated count as usable, while
  stated licences still bind) covers research use inside the project. A product needs a licence
  check per set, and sets with non-commercial licences must stay out of any shipped model.

## 5. What the task-crop table says about origin and rights (read 2026-12-01)

With the user's ok of 2026-12-01, one table was read in memory on machine01: `taskcrops_df` of
dataset version 261023, plain style (143,152 rows, 15 columns). The datasource list was taken from
its `datasource_id` and path columns; no other table and no image was opened, and nothing was
written to the data root. Aggregates only below.

**Finding 1. The dataset holds no record of rights.** The table's columns are identifiers, the
labelling project, the datasource number, crop boxes, image hashes, the path and the image size.
None states origin, owner, consent, contract or licence. No such register was found in the docs
or the notes either. So the rights cannot be audited from the data; they have to come from
whoever collected each datasource.

**Finding 2. Folder layout gives a weak hint of origin for part of the data.**

Table 3. The 72 datasources of dataset version 261023 grouped by the folder layout of their image
paths (my grouping; n = 29,468 images; the origin reading is a guess from layout alone).

| Folder layout | Datasources | Images | Share of images | Likely origin (guess) |
|---|---:|---:|---:|---|
| One placeholder folder, no origin words | 49 | 17,262 | 58.6% | Not stated; probably the team's own collections |
| Folders named for a training, validation and test split | 7 | 2,988 | 10.1% | Downloaded machine-learning datasets |
| Folders named for classes | 6 | 2,184 | 7.4% | Downloaded classification datasets |
| Other named folders | 9 | 6,458 | 21.9% | Mixed; not readable from layout |
| No sub-folder | 1 | 576 | 2.0% | Not stated |

So at least 13 datasources with 5,172 images (17.6%) look like public downloads whose licences
must be checked one by one before any commercial use, and 49 datasources with 17,262 images
(58.6%) carry no origin hint at all.

**Finding 3. Concentration.** Images per datasource: median 193, quartiles 53 and 584, largest
3,297. The 10 largest datasources hold 50.0% of the images and the 20 largest hold 73.2%; 18
datasources have 50 images or fewer. A rights check of the 20 largest covers about three quarters
of the data.

**Finding 4. Smaller points.** 96 of 29,320 image hashes occur in more than one datasource
(duplicates across sources). 30 of the 38 labelling projects have rows in this table; the two
projects named for book images have none, so the number of book images cannot be counted from
this table. File types: 26,709 PNG, 1,693 BMP, 1,066 JPEG.

**What follows.** The first step of Stage 0 of the study's plan (foundations: rights audit) cannot
be done by analysis. It needs a **rights register**: one row per datasource with origin type (own
clinic, partner, public set, book, scraped), owner, consent or contract basis, licence text and
whether commercial use is allowed. Datasource names are folder names, so the register belongs
with the data on machine01 (as a new table under the dataset's `derived/` folder), with only
counts in the notes. Filling it needs the people who collected the data; starting with the 20
largest datasources is enough for a first answer.
