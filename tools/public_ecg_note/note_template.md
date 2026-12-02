# 2026-12-01

A list of public electrocardiogram (ECG, the recording of the heart's electrical activity) datasets,
made at the user's request by Claude (Fable 5.2). A general list: it is not tied to a project
dataset, a board task or a research epic, and it proposes no change to the project's work, which is
on ultrasound. Exploratory. No dataset was downloaded; only public record pages, record listings
and web-search results were read, all on 2026-12-01.

## Done

- Listed public ECG datasets in 14 tables by kind of recording (Tables 2 to 15, @@TOTAL@@ rows; a
  few rows hold a group of sets), and 14 hubs and catalogues where such datasets live (Table 1).
  @@PNROWS@@ of the rows are on PhysioNet
  (physionet.org, a public repository of recorded body signals); a further {{N_PN_OTHER}} PhysioNet
  projects where ECG is only a side signal are named in one paragraph.
- Each row says how it was checked (the "Check" column, or the table caption for PhysioNet rows).
  Counts are as the source states them.

## Summary

1. **PhysioNet holds most of the open sets.** Its project list has 469 databases and 36 challenges
   (latest versions). 126 databases and 18 challenges name ECG, Holter or arrhythmia in the title,
   abstract or topics: 111 databases are open, 8 need credentialing, 7 need a signed agreement.
2. **The largest sets that anyone can download** are MIMIC-IV-ECG (about 800,000 12-lead ECGs,
   nearly 160,000 patients, Table 2), CODE-15% (345,779 exams, 233,770 patients, Table 3), the
   Chapman-Shaoxing and Ningbo set (45,152 patients, Table 2), SPH (25,770 records, Table 3) and
   PTB-XL (21,799 records, Table 2). For long single-lead recordings: Icentia11k (11 thousand
   patients, up to 2 weeks each, non-commercial licence, Table 4).
3. **The largest sets overall need an application.** The Harvard-Emory ECG Database (over 10 million
   ECGs), the full CODE and CODE-II cohorts (over 2 million each), UK Biobank and the sleep cohorts
   of the National Sleep Research Resource are in Table 14.
4. **2025 and 2026 added many sets.** New rows published in those years include EchoNext, the
   Leipzig children's set, four sets from Zhengzhou University (children, ventricular arrhythmia,
   critical values, a multimodal set), an acute coronary syndrome set, the VitalDB Arrhythmia
   Database, the Noise Holter Database, a long-term ECG and wrist PPG set with atrial fibrillation
   episodes, and CODE-II.
5. **The list is wide, not complete.** Zenodo alone returned 223 dataset records with an ECG word in
   the title, and the DataCite registry 1,774 dataset DOIs (versions and unrelated hits included).
   Small sets, supplementary tables and class projects were left out; the section "What was not
   covered" names the gaps.

## How the list was made

1. **PhysioNet.** The public project list
   (`https://physionet.org/api/v1/project/published/`, 778 project versions, 575 latest) was
   fetched and filtered for the words ECG, EKG, electrocardio-, Holter, arrhythmi-, 12-lead and
   vectorcardio- in title, abstract and topics. A second pass fetched 34 project pages that the
   filter missed or that were doubtful (4 did not exist) and counted ECG mentions on each page. Title, version, year,
   access class, licence, size and DOI in the PhysioNet tables come from that list; the content
   phrase was written from the abstract in the same list (for about a dozen projects, from the project page).
2. **Other repositories.** Record searches through the public interfaces of Zenodo (223 title hits,
   all 9 result pages read), figshare (200 most-viewed hits), the DataCite DOI registry (300
   most-cited hits, and 152 distinct titles on Mendeley Data, IEEE DataPort, Science Data Bank,
   Kaggle, OSF, OpenNeuro, Hugging Face and figshare, newest first), Hugging Face (the 60 most-downloaded
   hits), Harvard Dataverse (34 hits) and Dryad (11 hits). For the sets that looked relevant
   the record itself was then fetched (about 30 Zenodo, 23 figshare, 5 Mendeley Data, 9 Hugging Face).
3. **Web search.** 26 searches for sets that these repositories do not hold (challenge sites,
   cohorts with an application, paid sets) and for reviews.
4. **Cross-check.** The catalogue of ECGBench (a Python package, version 1.0.0, that indexes 64
   public ECG datasets; [github.com/vlbthambawita/ECGBench](https://github.com/vlbthambawita/ECGBench))
   was read file by file (63 of 64 files fetched). Every dataset in those 63 files is in this note.

**Check classes** used in the tables. *API*: the record was fetched from the host's public
interface and read. *Page*: the project page was fetched and read. *Listing*: only title, date and
DOI were seen in a search listing; the content was not read. *Search*: facts come from web-search
results; the source page was not opened. *Catalogue*: taken from the ECGBench catalogue, not from
the source.

**PhysioNet access classes**, in PhysioNet's own words: "Open Access: Accessible by all users, with
minimal restrictions on reuse. Restricted Access: Accessible by registered users who sign a Data Use
Agreement. Credentialed Access: Accessible by registered users who complete the credentialing
process and sign a Data Use Agreement."

## Observations

### Where public ECG datasets live

**Table 1. Hubs and catalogues that hold or index public ECG datasets, as searched on 2026-12-01.**

| Hub | What was found there | Access | Check |
|---|---|---|---|
| [PhysioNet](https://physionet.org/about/database/) | 126 databases and 18 challenges that name ECG; the classic arrhythmia sets, the MIMIC waveform sets, most recent 12-lead sets | Open, restricted or credentialed, per project | API |
| [Zenodo](https://zenodo.org) | 223 dataset records with an ECG word in the title; CODE-15%, CODE-test, SaMi-Trop, IKEM, IRIDIA-AF, MedalCare-XL and many small sets | Open or restricted per record; licence per record | API |
| [figshare](https://figshare.com) | Data of journal papers (many from the journal Scientific Data): SPH, Chapman-Shaoxing, the Zhengzhou University sets | Open; licence per record | API |
| [Mendeley Data](https://data.mendeley.com) | Small sets, several of ECG images | Open; licence per record | API (5 records), Listing |
| IEEE DataPort | Small sets, seen only as DOI listings | Not checked | Listing |
| Science Data Bank | A few sets, seen only as DOI listings | Not checked | Listing |
| [Hugging Face Datasets](https://huggingface.co/datasets?search=ecg) | Mostly copies of PhysioNet sets, and sets that pair ECG with text or images | Open or gated per record | API |
| [Harvard Dataverse](https://dataverse.harvard.edu) and [Dryad](https://datadryad.org) | A few small sets | Open; licence per record | Listing |
| [BDSP](https://bdsp.io) (Brain Data Science Platform) | The Harvard-Emory ECG Database | Credentialed, with a data use agreement | API |
| [National Sleep Research Resource](https://sleepdata.org/datasets) | Sleep study cohorts that include an ECG channel | Application and data use agreement, as web sources say | Search (the site failed the secure-connection check in the fetch) |
| [Challenge site of PhysioNet](https://moody-challenge.physionet.org/) | Challenge 2024 (ECG images) and Challenge 2025 (Chagas disease) pages | Open pages; data per challenge | Page |
| Kaggle | Copies of PhysioNet sets and derived sets; 11 Kaggle DOIs seen in DataCite | Not checked | Listing |
| [ECGBench catalogue](https://github.com/vlbthambawita/ECGBench) | An index of 64 public ECG datasets with access class, licence and counts | Open (MIT licence for the package) | API |
| [DataCite](https://api.datacite.org) | A registry of DOIs: 1,774 dataset DOIs with an ECG word in the title | Open registry | API |

### 12-lead clinical ECG

**Table 2. 12-lead and other multi-lead clinical ECG datasets on PhysioNet. Version, year, access
class, licence, size and DOI are from the PhysioNet project list read on 2026-12-01 (check class:
API).**

{{PN_12LEAD}}

CinC: Computing in Cardiology (the conference that runs the yearly PhysioNet challenge). CPSC: China
Physiological Signal Challenge. ICD-10: International Classification of Diseases, 10th revision.
SCP-ECG: a standard format and statement list for ECGs. SNOMED CT, OMOP-CDM: standard medical
vocabularies. ODC-By, ODbL: Open Data Commons Attribution and Open Database licences. CC BY: Creative
Commons Attribution; NC: non-commercial; SA: share-alike. The Georgia 12-lead ECG Challenge Database
is available only inside the two challenge rows.

**Table 3. 12-lead clinical ECG datasets on other hosts.**

| Dataset | Content, as the source states it | Access and licence | Where | Check |
|---|---|---|---|---|
| CODE-15% | 345,779 exams from 233,770 patients, a 15% sample of the patients of the CODE cohort; Telehealth Network of Minas Gerais, Brazil, 2010 to 2016; 46.3 GB | Open; CC BY 4.0 | [zenodo.org/records/4916206](https://zenodo.org/records/4916206), v1.0.0 (2021) | API |
| CODE-test | 827 tracings from different patients, labelled for 6 abnormalities by cardiologists, residents and students; the test set of the paper [10.1038/s41467-020-15432-4](https://doi.org/10.1038/s41467-020-15432-4) | Open; CC BY 4.0 | [zenodo.org/records/3765780](https://zenodo.org/records/3765780), v1.0.3 (2020) | API |
| SaMi-Trop | 12-lead traces with age and death annotations; a subset of a cohort of 1,959 patients with chronic Chagas cardiomyopathy (1,631 records, as the Challenge 2025 page states) | Open; CC BY 4.0 | [zenodo.org/records/4905618](https://zenodo.org/records/4905618) (2021) | API, Page |
| CODE-II-open | 15,000 exams, one per patient (12,000 training, 3,000 validation), drawn from CODE-II (2,735,269 ECGs of 2,093,807 adults) | Described as open; the download place was not confirmed | Paper: [10.1038/s41746-026-02704-4](https://doi.org/10.1038/s41746-026-02704-4) | Search |
| CPSC 2018 | 6,877 12-lead recordings of 6 to 60 s at 500 Hz (as the PhysioNet challenge page states); one normal and eight abnormal classes | Open; CC BY 4.0 as the ECGBench catalogue states | `http://2018.icbeb.org/Challenge.html` (not opened); also inside PhysioNet/CinC Challenge 2020 (Table 2) | Search, Catalogue |
| Chapman-Shaoxing, first release | 12-lead ECGs "covering more than 10,000 patients" (10,646 in the ECGBench catalogue) | Open; no licence shown for the collection (CC0 1.0 in the ECGBench catalogue) | [10.6084/m9.figshare.c.4560497](https://doi.org/10.6084/m9.figshare.c.4560497); paper [10.1038/s41597-020-0386-x](https://doi.org/10.1038/s41597-020-0386-x) | API, Catalogue |
| Ningbo First Hospital, origins of idiopathic ventricular arrhythmia | 12-lead ECGs of "more than 300 patients" (334 in the ECGBench catalogue) treated by catheter ablation; label: the outflow tract where the arrhythmia starts | Open; no licence shown for the collection (CC BY 4.0 in the ECGBench catalogue) | [10.6084/m9.figshare.c.4668086.v2](https://doi.org/10.6084/m9.figshare.c.4668086.v2) | API, Catalogue |
| SPH (Shandong Provincial Hospital) | 25,770 12-lead records of 10 to 60 s at 500 Hz from 24,666 patients (2019-08 to 2020-08); diagnostic statements that follow the AHA/ACC/HRS recommendations; 46.04% of records have an abnormality | Open; no licence shown for the collection (CC BY 4.0 in the ECGBench catalogue) | [10.6084/m9.figshare.c.5779802.v1](https://doi.org/10.6084/m9.figshare.c.5779802.v1); paper [10.1038/s41597-022-01403-5](https://doi.org/10.1038/s41597-022-01403-5) | API |
| ZZU pECG (children) | 14,190 records of 5 to 120 s at 500 Hz from 11,643 hospitalised children aged 0 to 14 years (12,334 with 12 leads, 1,856 with 9 leads), 2018 to 2024; disease diagnoses; 4.1 GB | Open; CC BY | [10.6084/m9.figshare.27078763.v1](https://doi.org/10.6084/m9.figshare.27078763.v1) (2025); paper [10.1038/s41597-025-05225-z](https://doi.org/10.1038/s41597-025-05225-z) | API |
| ZZU-VADB (ventricular arrhythmia) | 11,467 12-lead records; 3.1 GB | Open; CC BY 4.0 | [10.6084/m9.figshare.33942946.v2](https://doi.org/10.6084/m9.figshare.33942946.v2) (2026) | API |
| ZZU-ZUA ECG critical value database | 20,126 12-lead records of 7 to 198 s at 500 Hz from 9,785 patients (2015-06 to 2024-11); 15 types of critical arrhythmia, checked by physicians; 4.4 GB | Open; CC BY 4.0 | [10.6084/m9.figshare.31229326.v3](https://doi.org/10.6084/m9.figshare.31229326.v3) (2026) | API |
| ECG dataset for acute coronary syndrome prediction | 19,955 12-lead ECGs; 1.4 GB | Open; CC0 | [10.6084/m9.figshare.29925314.v1](https://doi.org/10.6084/m9.figshare.29925314.v1) (2026); paper [10.1038/s41597-026-07278-0](https://doi.org/10.1038/s41597-026-07278-0) | API |
| Multimodal cardiac database (ECG, NT-proBNP, echocardiography) | 12-lead ECG signals with a blood marker of heart strain and echocardiography measurements; First Affiliated Hospital of Zhengzhou University, 2018 to 2025; 4.5 GB | Open; CC BY 4.0 | [10.6084/m9.figshare.33099560.v1](https://doi.org/10.6084/m9.figshare.33099560.v1) (2026) | API |
| pECG-Norm | Normal ECGs of children by age (count not read) | Open; CC BY 4.0 | [10.6084/m9.figshare.31922949.v4](https://doi.org/10.6084/m9.figshare.31922949.v4) (2026) | API (title and licence only) |
| IKEM | 98,130 ECGs from 30,290 patients of the Institute for Clinical and Experimental Medicine, Prague; the record says 12-lead, 10 s, 500 Hz; the ECGBench catalogue found 8 stored leads and 8.192 s; 6.7 GB | Open; licence "other" on the record (CC BY-NC-ND 4.0 in the ECGBench catalogue) | [zenodo.org/records/8393007](https://zenodo.org/records/8393007), v1.0.0 (2023) | API, Catalogue |
| GU-ECG (Gazi University) | ECGs of 74 patients with coronary artery disease, recorded around a planned coronary angioplasty | Open; CC BY 4.0 | [10.17632/zhr5zsngtg.1](https://doi.org/10.17632/zhr5zsngtg.1) (2021) | API |
| Prediabetes from single-lead ECG (data of a paper) | 16,766 ECG records, each a 5,000 by 12 matrix; 1.1 GB | Open; CC BY 4.0 | [zenodo.org/records/16416031](https://zenodo.org/records/16416031) (2025) | API |
| ECGs of patients with chronic pulmonary disease (PNTD sample) | Anonymised 12-lead ECGs with clinical data, ECG measurements and diagnostic conclusions; 2.2 GB | Open; CC BY 4.0 | [zenodo.org/records/20127830](https://zenodo.org/records/20127830) (2026) | API |
| 12-lead ECG during an oral glucose tolerance test | 12-lead recordings with clinical data for metabolic syndrome research, Universidad Simón Bolívar; 2.6 GB | Open; CC BY 4.0 | [zenodo.org/records/19407654](https://zenodo.org/records/19407654) (2026) | API |
| ISP ECG delineation dataset | 475 records with P wave, QRS complex and T wave marked by two cardiologists | Open; CC BY-ND 4.0 | [zenodo.org/records/14679837](https://zenodo.org/records/14679837) (2025) | API |
| ISP Multi-expert Electrocardiography Dataset | Not described on the record | Open; CC BY-NC 4.0 | [zenodo.org/records/13335524](https://zenodo.org/records/13335524) (2024); newer record [24021589](https://zenodo.org/records/24021589) (2026) | API (title and licence only) |
| Resting ECG Segmentation Dataset (RDB) | Derived: 2,398 recordings of 10 s from the Chapman-Shaoxing set with P waves, QRS complexes and T waves marked on all 12 leads | Open; CC BY 4.0 | [10.6084/m9.figshare.28892186.v4](https://doi.org/10.6084/m9.figshare.28892186.v4) (2026) | API |
| Brugada ECG Database (Chinese University of Hong Kong) | "ECG measurements" of 119 patients with Brugada syndrome; whether waveforms are included was not checked | Open; CC0 | [zenodo.org/records/3266179](https://zenodo.org/records/3266179) (2019) | API |
| ECG-ViEW II | Numbers only, no waveforms: ECG intervals and axes of all patients of one centre, 1994 to 2013, with age, sex and other patient data | Open; CC BY 4.0 | Paper and data: [10.1371/journal.pone.0176222](https://doi.org/10.1371/journal.pone.0176222) | API |
| CardioECG sample | A sample only: 85 12-lead recordings of 40 patients, with and without cardiomyopathy | Open; CC BY 4.0 | [10.6084/m9.figshare.34751441.v1](https://doi.org/10.6084/m9.figshare.34751441.v1) (2026) | API |
| Tianchi Hefei Hi-tech Cup competition | First round 24,106 samples in 55 classes, second round 20,096 samples in 34 classes, as a paper that used them reports | Not checked; the competition page was not found | Paper that used the data: [arXiv 2206.10592](https://arxiv.org/pdf/2206.10592) | Search |

AHA/ACC/HRS: American Heart Association, American College of Cardiology, Heart Rhythm Society. CC0:
Creative Commons public-domain dedication; ND: no derivatives. Seen as listings only, content not
read: "Electrocardiograms for Cardiac Arrest Rhythm Identification" (Harvard Dataverse,
[10.7910/DVN/M7D4MK](https://doi.org/10.7910/DVN/M7D4MK), 2026); "Leadless 3-Node Derived 12-Lead
ECG Dataset" (Science Data Bank, [10.57760/sciencedb.01ayu](https://doi.org/10.57760/sciencedb.01ayu),
2026); "Intraoperative ventricular arrhythmia (IOVA)" (Science Data Bank,
[10.57760/sciencedb.13905](https://doi.org/10.57760/sciencedb.13905), 2024); "Anonymized QT/QTc
dataset of 3467 electrocardiograms from athletes aged 12-35 years"
([zenodo.org/records/24163489](https://zenodo.org/records/24163489), 2026).

### Ambulatory, Holter, arrhythmia and single-lead ECG

**Table 4. Ambulatory (Holter), arrhythmia and other one-lead to three-lead ECG datasets on
PhysioNet. Version, year, access class, licence, size and DOI are from the PhysioNet project list
read on 2026-12-01 (check class: API).**

{{PN_AMB}}

AF: atrial fibrillation. PAF: paroxysmal (coming and going) atrial fibrillation. ST: the ST segment
of the ECG, which shifts in ischaemia. QT: the QT interval. Seven older PhysioNet challenges (2000,
2001, 2003, 2004, 2005, 2006, 2008) reuse databases of this table and of Table 2 and have no row of
their own.

**Table 5. Ambulatory, wearable and single-lead ECG datasets on other hosts.**

| Dataset | Content, as the source states it | Access and licence | Where | Check |
|---|---|---|---|---|
| IRIDIA-AF | Long-term Holter recordings of paroxysmal atrial fibrillation (counts not read); 10.5 GB | Open; CC BY 4.0 | [zenodo.org/records/8405941](https://zenodo.org/records/8405941) (2023) | API |
| Long-term ECG and wrist PPG with annotated atrial fibrillation episodes | Long-term ECG with wrist PPG (counts not read); 62.7 GB | Open; a non-commercial licence ("other-nc" on the record) | [zenodo.org/records/23921320](https://zenodo.org/records/23921320) (2026) | API |
| CACHET-CADB | 259 days of single-channel ECG at 1,024 Hz from 24 patients in free living, with activity, symptoms and other context; 1,602 ten-second samples labelled by two cardiologists | Not checked | [10.11583/DTU.14547264](https://doi.org/10.11583/DTU.14547264) | Search |
| CPSC 2019 | 2,000 single-lead recordings of 10 s at 500 Hz with QRS annotations | Not checked for the original; a copy on Zenodo is CC BY 4.0 | Copy: [zenodo.org/records/23179391](https://zenodo.org/records/23179391) (2026) | Search, Listing |
| CPSC 2020 | 10 single-lead recordings of about 24 hours at 400 Hz with premature ventricular and supraventricular beats marked | Not checked | Challenge site not opened | Search |
| wECGdb | ECG from a wrist-worn device in patients with acute myocardial infarction (counts not read); 1.0 GB | Open; CC BY 4.0 | [zenodo.org/records/15235775](https://zenodo.org/records/15235775) (2025) | API |
| WatchMyHeart | 186 resting recordings of 30 s from 93 healthy volunteers with two smartwatches (512 Hz and 500 Hz) | Open; CC BY 4.0 | [zenodo.org/records/20729337](https://zenodo.org/records/20729337) (2026) | API |
| TELE ECG Database | 250 telehealth ECG records made with dry metal electrodes, with annotated QRS | Not checked | [10.7910/DVN/QTG0EP](https://doi.org/10.7910/DVN/QTG0EP) (2016) | Listing |
| GUDB (Glasgow University ECG database) | 25 subjects in five activities (sitting, a maths test, walking, jogging, hand bike); 250 Hz, 24 bits; annotated R peaks | Open; CC BY 4.0 | [10.5525/gla.researchdata.716](https://doi.org/10.5525/gla.researchdata.716) | Search |
| CYBHi (Check Your Biosignals Here initiative) | "Off-the-person" ECG for biometrics (identifying a person by ECG); 0.5 GB | Open; CC BY 4.0 | [zenodo.org/records/2381823](https://zenodo.org/records/2381823) | API |
| Heartprint | 1,539 records of 15 s from 199 subjects in several sessions over ten years, for identifying a person by ECG | Open; CC BY 4.0 | [10.6084/m9.figshare.20105354.v3](https://doi.org/10.6084/m9.figshare.20105354.v3); paper [10.3390/data7100141](https://doi.org/10.3390/data7100141) | API |
| NCKU CBIC ECG Database | Lead II ECG of 6 patients, four hours a day, with labels for motion artefact and baseline wander | Open; CC BY 4.0 | [10.6084/m9.figshare.23807286.v1](https://doi.org/10.6084/m9.figshare.23807286.v1) (2023) | API |
| Dry ECG Dataset (NSIR) | 149 single-lead signals at 500 Hz: normal, power-line interference, electrode contact noise | Open; CC BY 4.0 | [zenodo.org/records/13147251](https://zenodo.org/records/13147251) (2024) | API |
| ECG in High Intensity Exercise Dataset | ECG segments used to test R-peak detectors during hard exercise | Open; CC BY 4.0 | [zenodo.org/records/5727800](https://zenodo.org/records/5727800) (2021) | API |
| Surface ECG during relaxation in healthy subjects | ECG of 71 university students (the title says 70) | Open; CC BY 4.0 | [zenodo.org/records/5736849](https://zenodo.org/records/5736849) (2021) | API |
| ZZU-ecgQA | Quality of wearable ECG data; not described on the record | Open; CC BY 4.0 | [10.6084/m9.figshare.31957821.v5](https://doi.org/10.6084/m9.figshare.31957821.v5) (2026) | API (title and licence only) |

Seen as listings only: "ECG datasets of young healthy adults"
([zenodo.org/records/7546094](https://zenodo.org/records/7546094), 2023); "Open ECG Dataset for
Biometric Identification Using the Apple Watch"
([zenodo.org/records/18822502](https://zenodo.org/records/18822502), 2026); "ECG Data From Cyclists
Recorded With Polar H10" ([zenodo.org/records/16735771](https://zenodo.org/records/16735771), 2025);
a test set for atrial fibrillation screening on 24-hour Holter recordings (Mendeley Data,
[10.17632/44htzjcgsz.5](https://doi.org/10.17632/44htzjcgsz.5), 2024).

### Intensive care, operating room and emergency department

**Table 6. Bedside-monitor datasets on PhysioNet that include ECG waveforms. Version, year, access
class, licence, size and DOI are from the PhysioNet project list read on 2026-12-01 (check class:
API).**

{{PN_ICU}}

ICU: intensive care unit. PPG: photoplethysmogram (the light-based pulse signal). EEG:
electroencephalogram. On other hosts: atrial fibrillation labels for ECGs of the MIMIC-III matched
subset ([10.6084/m9.figshare.12149091.v1](https://doi.org/10.6084/m9.figshare.12149091.v1), CC BY
4.0, API); "Electrocardiography and vital signs recorded in patients with subarachnoid hemorrhage"
(Dryad, [10.5061/dryad.rfj6q57kw](https://doi.org/10.5061/dryad.rfj6q57kw), 2024, Listing).

### ECG with other body signals: wearables, exercise, stress

**Table 7. Datasets on PhysioNet that record ECG together with other signals, or with a wearable
device. Version, year, access class, licence, size and DOI are from the PhysioNet project list read
on 2026-12-01 (check class: API).**

{{PN_WEAR}}

**Table 8. Datasets on other hosts that record ECG together with other signals.**

| Dataset | Content, as the source states it | Access and licence | Where | Check |
|---|---|---|---|---|
| Multi-channel ECG and heart sound dataset for heart failure with reduced ejection fraction | 2,480 pairs of ECG and heart sound recordings made together, from 620 subjects | Open; CC BY 4.0 | [zenodo.org/records/16934966](https://zenodo.org/records/16934966) (2025) | API |
| Ballistocardiogram dataset with reference ECG, bedside | Ballistocardiogram with reference ECG, for heart rhythm assessment at the bedside (counts not read); 17.6 GB | Open; CC BY 4.0 | [10.6084/m9.figshare.28643153.v1](https://doi.org/10.6084/m9.figshare.28643153.v1) (2025) | API |
| iAMwell | ECG, PPG and respiration of athletes and non-athletes at rest, in exercise and in recovery; 1.3 GB | Open; CC BY 4.0 | [zenodo.org/records/3662152](https://zenodo.org/records/3662152) | API |
| Clinically recorded radar vital signs with reference signals | 30 subjects, 86,459 s: radar with ECG, impedance cardiogram and continuous blood pressure as reference | Open; CC BY 4.0 | [10.6084/m9.figshare.12186516](https://doi.org/10.6084/m9.figshare.12186516); paper [10.1038/s41597-020-00629-5](https://doi.org/10.1038/s41597-020-00629-5) | Search |
| PPG-DaLiA | 15 subjects, about 2.5 hours of daily activities: PPG with ECG, respiration and motion | Not checked | URL not checked | Search |
| CapnoBase | 42 cases of 8 minutes during surgery and anaesthesia, children and adults: ECG, PPG, respiration | Not checked | URL not checked | Search |
| PulseDB | 5,245,454 segments of 10 s of ECG, PPG and arterial pressure from 5,361 subjects; built from the MIMIC-III waveform set and VitalDB (Table 6) | Follows its two sources; not checked | [github.com/pulselabteam/PulseDB](https://github.com/pulselabteam/PulseDB) | Search |
| Aurora-BP | Over 1,000 participants; signals for blood pressure estimation | Access route not found | URL not checked | Search |
| WESAD | 15 participants in baseline, stress and amusement; chest ECG at 700 Hz and a wrist device | Not checked | URL not checked | Search |
| DREAMER | EEG and ECG of 23 participants watching film clips, with their own ratings of emotion | Restricted: the files are not open on the record | [zenodo.org/records/546113](https://zenodo.org/records/546113); paper [10.1109/JBHI.2017.2688239](https://doi.org/10.1109/JBHI.2017.2688239) | API |
| AMIGOS, ASCERTAIN, MAHNOB-HCI, SWELL-KW, CASE | Emotion and stress sets with ECG among the signals: 40 participants (AMIGOS), 58 (ASCERTAIN), 27 or 30 (MAHNOB-HCI, sources differ); SWELL-KW records office work with ECG at 2,048 Hz | Not checked | URLs not checked | Search |
| PsPM datasets | 27 records of psychology experiments (many on fear conditioning) with ECG, skin conductance and respiration | Open; CC BY 4.0 on 26 records, CC BY-SA 4.0 on one | Example: [zenodo.org/records/5573765](https://zenodo.org/records/5573765) | Listing |
| 12-lead ECG dataset for cognitive stress detection | Healthy young adults at baseline and under a thinking task; raw files of a Holter system | Open; CC BY 4.0 | [zenodo.org/records/19864426](https://zenodo.org/records/19864426) (2026) | API |
| Concurrent EEG, ECG and behaviour with transcranial electrical stimulation | EEG with ECG during brain stimulation; 26 GB to 35 GB per record | Open; CC BY 4.0 | [zenodo.org/records/15572614](https://zenodo.org/records/15572614) (2025) | Listing |

Ballistocardiogram: the small body movement caused by each heart beat. Seen as listings only:
"Mechanocardiograms with ECG reference" (IEEE DataPort,
[10.21227/vfcs-k196](https://doi.org/10.21227/vfcs-k196), 2018); "24-hour physiological monitoring:
Electrocardiogram, interstitial glucose, and ambulatory blood pressure" (Dryad,
[10.5061/dryad.qjq2bvqpk](https://doi.org/10.5061/dryad.qjq2bvqpk), 2025); "A dataset of
simultaneous collected ECG and PPG signals" (Mendeley Data,
[10.17632/pz2zzr8vhm.1](https://doi.org/10.17632/pz2zzr8vhm.1), 2026). A maintained list of PPG
datasets, several with ECG:
[peterhcharlton.github.io/post/ppg_datasets](https://peterhcharlton.github.io/post/ppg_datasets)
(Search).

### Sleep studies with an ECG channel

**Table 9. Sleep datasets on PhysioNet that include ECG. Version, year, access class, licence, size
and DOI are from the PhysioNet project list read on 2026-12-01 (check class: API).**

{{PN_SLEEP}}

On other hosts: the Helsinki Kids 1K set, EEG and ECG at sleep onset of 1,032 subjects aged 6 months
to 16 years ([zenodo.org/records/17138539](https://zenodo.org/records/17138539), CC BY 4.0, 6.6 GB,
API); ISRUC-Sleep, sleep studies of 100 subjects plus two smaller groups of 8 and 10, with one ECG
channel ([sleeptight.isr.uc.pt](https://sleeptight.isr.uc.pt/), Search). The large sleep cohorts are
in Table 14.

### Fetal ECG and animal ECG

**Table 10. Fetal and animal ECG datasets on PhysioNet. Version, year, access class, licence, size
and DOI are from the PhysioNet project list read on 2026-12-01 (check class: API).**

{{PN_FETAL}}

On other hosts: "Fetal electrocardiograms, direct and abdominal with reference heart beats
annotations", which includes a pregnancy part of 10 records of 20 minutes at 500 Hz
([10.6084/m9.figshare.10311029.v1](https://doi.org/10.6084/m9.figshare.10311029.v1), CC0, 0.2 GB,
API).

### Recordings inside the heart, body-surface mapping, and beat-interval sets

**Table 11. Electrophysiology datasets and sets that hold only beat intervals, on PhysioNet. Version,
year, access class, licence, size and DOI are from the PhysioNet project list read on 2026-12-01
(check class: API).**

{{PN_EP}}

On other hosts: EDGAR (Experimental Data and Geometric Analysis Repository,
[edgar.sci.utah.edu](https://edgar.sci.utah.edu/)), 26 experiments from ten institutions that record
the body surface and the heart surface together, free registration (Catalogue); "Electrocardiographic
Imaging via Posterior Sampling under Operator Discrepancy: Datasets"
([zenodo.org/records/24584696](https://zenodo.org/records/24584696), 2026, CC BY 4.0, 177.7 GB,
Listing).

### Synthetic ECG

**Table 12. Synthetic (computer-made) ECG datasets.**

| Dataset | Content, as the source states it | Access and licence | Where | Check |
|---|---|---|---|---|
| MedalCare-XL | "16,900 healthy and pathological synthetic 12 lead ECGs obtained through electrophysiological simulations" (16,842 in the ECGBench catalogue); 9.3 GB | Open; CC BY 4.0 | [zenodo.org/records/8068944](https://zenodo.org/records/8068944), v1.3 (2023) | API |
| Synthetic ECG database of accessory pathways in Wolff-Parkinson-White syndrome | 9,271 12-lead ECGs from one virtual heart model, varying the place and timing of the extra pathway; 3.1 GB | Open; CC BY 4.0 | [zenodo.org/records/10949804](https://zenodo.org/records/10949804) (2024) | API |
| DeepFake ECG | 150,000 12-lead ECGs of 10 s made by a generative network trained on 7,233 real normal ECGs | Open; CC BY 4.0 on the Hugging Face copy | [osf.io/6hved](https://osf.io/6hved); [huggingface.co/datasets/deepsynthbody/deepfake_ecg](https://huggingface.co/datasets/deepsynthbody/deepfake_ecg) | Search; API for the licence |
| Model for simulating ECG and PPG with arrhythmia episodes | A simulation model, listed by PhysioNet as software; 5.1 GB | Open | [physionet.org/content/ecg-ppg-simulator-arrhythmia](https://physionet.org/content/ecg-ppg-simulator-arrhythmia/), v1.3.1 (2022) | API |

The Fetal ECG Synthetic Database is in Table 10. Seen as a listing only: "Simulated
electrocardiogram and photoplethysmogram signals modulated by respiration"
([10.6084/m9.figshare.16473642](https://doi.org/10.6084/m9.figshare.16473642), 2021).

### ECG as images, and ECG with text

**Table 13. Datasets of ECG images (paper printouts, photographs, plotted signals) and datasets that
pair ECG with text.**

| Dataset | Content, as the source states it | Access and licence | Where | Check |
|---|---|---|---|---|
| ECG-Image-Database | 35,595 ECG images with imaging and scanning artefacts, made from 1,977 12-lead records (977 from PTB-XL, 1,000 from Emory Healthcare), with the signals as ground truth | Not checked; the PhysioNet address tried returned "not found" | Paper: [arXiv 2409.16612](https://arxiv.org/abs/2409.16612) | Search |
| PhysioNet Challenge 2024 (digitization and classification of ECG images) | Training set: the PTB-XL signals and labels (21,799 recordings), with code that makes the images | Open page | [moody-challenge.physionet.org/2024](https://moody-challenge.physionet.org/2024/) | Page |
| GenECG | 21,799 ECG images made from PTB-XL without flaws, and the same 21,799 with flaws as in photographed ECGs | Open; CC BY 4.0 | [huggingface.co/datasets/edcci/GenECG](https://huggingface.co/datasets/edcci/GenECG) | Search; API for the licence |
| PM-ECG-ID (PMcardio ECG Image Database) | Images made from 100 PTB-XL waveforms with paper deformations and several phones and lead layouts, for testing digitization; 33.9 GB | Open; GPL-3.0-or-later | [zenodo.org/records/13617673](https://zenodo.org/records/13617673) (2024) | API |
| PTB-XL-Image-17K | 17,271 synthetic 12-lead ECG images made from PTB-XL | Not checked | [arXiv 2602.07446](https://arxiv.org/abs/2602.07446) | Search |
| ECG Images dataset of Cardiac Patients | ECG images from the Ch. Pervaiz Elahi Institute of Cardiology, Multan, Pakistan; 929 images in four classes as later papers report | Open; CC BY 4.0 | [10.17632/gwbz3fsgp8.2](https://doi.org/10.17632/gwbz3fsgp8.2), v2 (2021) | API; Search for the count |
| SSMCH-ECG | 849 images of paper 12-lead ECGs from a hospital in Dhaka, Bangladesh: 434 normal, 344 abnormal, 71 myocardial infarction; 1.1 GB | Open; CC BY 4.0 | [10.6084/m9.figshare.31980015.v2](https://doi.org/10.6084/m9.figshare.31980015.v2) (2026) | API |
| Multi-modal ECG and electronic health record dataset for cardiac diagnosis | 585 images of 12-lead ECGs from 200 patients (coronary care unit and emergency room) with clinical record data | Open; CC BY-NC 4.0 | [10.17632/kr52vyy8nr.1](https://doi.org/10.17632/kr52vyy8nr.1) (2026) | API |
| CARDIO-ML-ED | ECG recordings as images with structured clinical data of 574 patients | Open; CC BY 4.0 | [10.17632/zfszfmpb82.2](https://doi.org/10.17632/zfszfmpb82.2) (2026) | API |
| Open ECG Digitizer development dataset | Data for building an ECG digitizer (content not read) | Open; Apache-2.0 | [huggingface.co/datasets/Ahus-AIM/Open-ECG-Digitizer-Development-Dataset](https://huggingface.co/datasets/Ahus-AIM/Open-ECG-Digitizer-Development-Dataset) | API (licence only) |
| ECG-QA | Questions and answers about ECGs, built on PTB-XL and MIMIC-IV-ECG | Not checked | [github.com/Jwoo5/ecg-qa](https://github.com/Jwoo5/ecg-qa) | Search |
| ECGInstruct | Over one million instruction samples on ECG images, drawn from PTB-XL, ECG-QA, MIMIC-IV-ECG and other sets | Open; Apache-2.0 | [huggingface.co/datasets/PULSE-ECG/ECGInstruct](https://huggingface.co/datasets/PULSE-ECG/ECGInstruct) | Search; API for the licence |
| ECGBench of the PULSE project (a test set, not the catalogue of Table 1) | Test questions on ECG images | Open; no licence stated on the record | [huggingface.co/datasets/PULSE-ECG/ECGBench](https://huggingface.co/datasets/PULSE-ECG/ECGBench) | API (licence only) |
| MEETI | MIMIC-IV-ECG signals with plotted images, measured features and interpretation text | Open on the record listing | [zenodo.org/records/18523205](https://zenodo.org/records/18523205) (2026); [arXiv 2507.15255](https://arxiv.org/html/2507.15255v1) | Listing, Search |
| ECG-Grounding; ECG-Protocol-Guided-Grounding-CoT; ECG-Reasoning-Benchmark | Text sets for explaining or reasoning about ECGs (content not read) | Open; Apache-2.0 (first two), ODbL (third) | Hugging Face: [LANSG/ECG-Grounding](https://huggingface.co/datasets/LANSG/ECG-Grounding), [PKUDigitalHealth/ECG-Protocol-Guided-Grounding-CoT](https://huggingface.co/datasets/PKUDigitalHealth/ECG-Protocol-Guided-Grounding-CoT), [Jwoo5/ECG-Reasoning-Benchmark](https://huggingface.co/datasets/Jwoo5/ECG-Reasoning-Benchmark) | API (licence only) |

Text that comes with signal sets: MIMIC-IV-ECG links cardiologist reports, and MIMIC-IV-ECG-Ext-ICD
adds discharge diagnoses (Table 2); PTB-XL has SCP-ECG statements (Table 2). Seen as listings only:
"Multiple Synthetic ECG Image Datasets for Digitization, Lead region and lead name Detection"
([zenodo.org/records/15484519](https://zenodo.org/records/15484519), 2025); "ECG Image dataset for
Myocardial Infarction Complication" (Mendeley Data,
[10.17632/5dhyd9t26m.2](https://doi.org/10.17632/5dhyd9t26m.2), 2025); "Multi-Class 13-Lead Paper ECG
Image Dataset with 1D Signal Reconstruction" (IEEE DataPort,
[10.21227/c65z-k082](https://doi.org/10.21227/c65z-k082), 2026).

### Sets that need an application, a platform account with approval, or payment

**Table 14. ECG datasets outside PhysioNet that are not a free download. PhysioNet's own restricted
and credentialed projects are marked in Tables 2, 6, 7 and 9.**

| Dataset | Content, as the source states it | Access and licence | Where | Check |
|---|---|---|---|---|
| Harvard-Emory ECG Database (HEEDB) | 12-lead ECGs of 10 s from Massachusetts General Brigham sites and Emory; papers give 10,608,417 recordings of 1,818,247 patients for the Boston site and 1,452,964 recordings of 552,481 patients for Emory; the ECGBench catalogue gives 11,607,261 records of 2,167,795 patients; labels from the ECG machine's program and ICD codes; version 5.0 adds labels with human expert over-reads | Credentialed; BDSP Credentialed Health Data License 1.5.0 and data use agreement | [bdsp.io/content/heedb](https://bdsp.io/content/heedb/); data DOI [10.60508/rv6h-7d10](https://doi.org/10.60508/rv6h-7d10) | API for access and licence; Search and Catalogue for counts |
| CODE, full cohort | About 2.3 million 12-lead ECGs of about 1.7 million patients, Telehealth Network of Minas Gerais, Brazil | On request, for researchers at education or research institutions; files under embargo on the record | [figshare.scilifelab.se, record 15169716](https://figshare.scilifelab.se/articles/dataset/CODE_dataset/15169716) | Search, Catalogue |
| CODE-II, full cohort | 2,735,269 12-lead ECGs of 2,093,807 adult patients, same network | On request to the network; academic use only, as the catalogue record states | Paper: [10.1038/s41746-026-02704-4](https://doi.org/10.1038/s41746-026-02704-4) | Search |
| UK Biobank resting ECG | 12-lead resting ECGs of 10 s; the bulk data field lists 109,480 items of 95,069 participants | Approved research application | [Field 20205](https://biobank.ndph.ox.ac.uk/ukb/field.cgi?id=20205) | Search |
| National Sleep Research Resource cohorts (SHHS, MESA, MrOS, CFS and others) | Sleep studies with an ECG channel; nine cohorts with over 26,000 subjects in a 2018 description | Application and data use agreement, not read today | [sleepdata.org/datasets](https://sleepdata.org/datasets) | Search |
| THEW (Telemetric and Holter ECG Warehouse) | Holter and telemetry ECG sets of clinical studies, University of Rochester | Free for academic and non-profit groups, a fee for companies, as sources of 2008 to 2012 say | [PMC2989667](https://pmc.ncbi.nlm.nih.gov/articles/PMC2989667) | Search |
| Nightingale Open Science: emergency department ECGs (Brigham and Women's Hospital) | 104,000 ECG waveforms as the platform lists it (103,952 records of 30,933 patients in the ECGBench catalogue) | Non-commercial research on the platform's cloud; no download | [docs.ngsci.org/datasets/ed-bwh-ecg](https://docs.ngsci.org/datasets/ed-bwh-ecg/) | Search, Catalogue |
| Nightingale Open Science: cardiac arrest ECGs (National Taiwan University Hospital) | 24,106 ECG waveforms as the platform lists it (18,072 records of 10,950 patients in the ECGBench catalogue; the two counts differ) | As above | [docs.ngsci.org/datasets/arrest-ntuh-ecg](https://docs.ngsci.org/datasets/arrest-ntuh-ecg/) | Search, Catalogue |
| AHA Database for Evaluation of Ventricular Arrhythmia Detectors | 155 recordings in several arrhythmia classes | Paid; only from ECRI | [ecri.org AHA ECG DVD](https://www.ecri.org/Products/Pages/AHA_ECG_DVD.aspx) | Search |
| CSE database (Common Standards for Quantitative Electrocardiography) | About 1,000 short 12-lead or 15-lead recordings for testing diagnostic ECG programs | On CD-ROM; distributor and price not found | [PhysioNet page on other databases](https://archive.physionet.org/physiobank/other.shtml) | Search |
| TJC2021 (first Tongji Cup of ECG diagnosing) | Not described in the listing | Restricted record | [zenodo.org/records/13858898](https://zenodo.org/records/13858898) (2024) | Listing |

BDSP: Brain Data Science Platform. SHHS: Sleep Heart Health Study. MESA: Multi-Ethnic Study of
Atherosclerosis. MrOS: Osteoporotic Fractures in Men Study. CFS: Cleveland Family Study. ECRI: the
organisation that sells the AHA Database.

### Copies and derived subsets

**Table 15. Widely used copies and derived subsets of the datasets above. They add no new patients.**

| Dataset | Content, as the source states it | Access and licence | Where | Check |
|---|---|---|---|---|
| ECG Heartbeat Categorization Dataset (Kaggle) | 109,446 single beats in 5 classes at 125 Hz, cut from the MIT-BIH Arrhythmia Database and the PTB Diagnostic ECG Database | Kaggle account; not checked | URL not checked | Search |
| "ECG signals (1000 fragments)" | Fragments from the MIT-BIH Arrhythmia Database: 45 patients, 17 classes | Open; CC BY 4.0 | [10.17632/7dybx7wyfn.3](https://doi.org/10.17632/7dybx7wyfn.3); paper [10.1016/j.eswa.2017.09.022](https://doi.org/10.1016/j.eswa.2017.09.022) | API |
| Copies on Zenodo | MIT-BIH Arrhythmia Database ([3477543](https://zenodo.org/records/3477543)); Chapman-Shaoxing ([16789324](https://zenodo.org/records/16789324)); SPH-Mini, 100 records of SPH for software tests ([23193826](https://zenodo.org/records/23193826)); "ECG Rhythm LEAD I", PTB-XL records with sinus rhythm or atrial fibrillation only ([5711347](https://zenodo.org/records/5711347)); denoised Challenge 2020 ECGs ([6362422](https://zenodo.org/records/6362422)) | Open on the listings | Zenodo | Listing; API for 5711347 |
| Copies on Hugging Face and Kaggle | PTB-XL, MIMIC-IV-ECG, the Chapman-Shaoxing and Ningbo set, CPSC 2018, INCART, MIT-BIH, Brugada-HUCA under user accounts | Open or gated per copy; the original licence applies | [huggingface.co/datasets?search=ecg](https://huggingface.co/datasets?search=ecg) | Listing |

### PhysioNet projects where ECG is a side signal

{{N_PN_OTHER}} more PhysioNet projects name ECG but are not ECG datasets in the first place (for
example eye tracking of people who read ECGs, EEG sets with an ECG channel, PPG sets, a heart sound
challenge, a magnetic heart recording, machine-written ECG reports as text). Each is given with its
access class and licence from the project list: {{PN_OTHER}}.

### Other catalogues and reviews

- The ECGBench catalogue (Table 1) is the closest existing list: 64 datasets with access class,
  licence, counts and notes measured from the files. Two of its access classes differ from the
  PhysioNet project list read today: it gives MIMIC-IV-ECG as credentialed and the ECG-capable
  smartwatches set as restricted, while PhysioNet lists both as open (Tables 2 and 7). The PhysioNet
  list was used here.
- OpenECG, a benchmark paper ([arXiv 2503.00711](https://arxiv.org/abs/2503.00711)), put public
  12-lead sets together: 1,233,337 recordings of 483,837 patients from 9 centres (Search).
- A paper of the 2024 Computing in Cardiology conference on the history of public 12-lead ECG
  datasets names the main gap as the lack of clinical ground truth for the labels
  ([CinC2024-057](https://www.cinc.org/archives/2024/pdf/CinC2024-057.pdf), Search).
- The 2025 PhysioNet challenge on Chagas disease used 378,624 12-lead recordings from 6 sources, of
  which CODE-15%, SaMi-Trop and PTB-XL are public
  ([moody-challenge.physionet.org/2025](https://moody-challenge.physionet.org/2025/), Page;
  [arXiv 2510.02202](https://arxiv.org/abs/2510.02202), Search).

### What was not covered

- **Not complete.** Zenodo's 223 title hits and DataCite's 1,774 DOIs were screened by title; sets
  with few subjects, supplementary tables of papers, class projects and data of animal experiments
  were mostly left out. A set whose title has no ECG word was found only if a search or the ECGBench
  catalogue named it.
- **Hosts not searched directly.** Kaggle (needs an account), IEEE DataPort and Science Data Bank
  (seen only through DataCite), OSF, Synapse, OpenNeuro, Chinese competition platforms, and the
  National Sleep Research Resource site (the fetch failed the secure-connection check and was not
  forced).
- **Rows with a weak check.** A row marked Search, Listing or Catalogue was not read at its source.
  Its counts, licence and address need a look at the source before use.
- **Named from memory only, not checked today, so not in the tables:** the ECG sets of the UCR time
  series archive (ECG200, ECG5000), the UCI Arrhythmia data set, UofTDB (an ECG set for identifying
  persons), the Kansas ballistocardiogram set and the MIMIC PERform sets. Unverified.
- **No file was opened.** Formats, lead order, sampling rate per file and label quality were not
  checked on data.

### Cautions

- **The same recordings appear under several names.** PhysioNet/CinC Challenge 2020 and 2021 bundle
  CPSC 2018, PTB, PTB-XL, INCART, Georgia and the Chapman-Shaoxing and Ningbo set. The MIMIC-derived
  sets (MIMIC-IV-Ext-MDS-ED, Symile-MIMIC, MIMIC-IV-Ext-ECG-Glucose, PulseDB, the BIDMC set) reuse
  MIMIC patients. BUT PDB, the ECG fragment set and the Kaggle heartbeat set are cut from older
  databases. Most ECG image sets are made from PTB-XL. When sets are combined, remove duplicates by
  source and split by patient.
- **Licences differ.** Non-commercial: Icentia11k, I-CARE, ARGO, the ECG-capable smartwatches set
  (CC BY-NC-SA 4.0), IKEM (as the ECGBench catalogue reads it), the Mendeley ECG and health
  record set, the ISP multi-expert set, the long-term ECG and wrist PPG set. No derivatives: the ISP
  delineation set. Share-alike: Brugada-HUCA. "Open" on PhysioNet still means a licence with terms
  (mostly attribution).
- **No licence stated.** For such a row the project reads the set as usable under DEC-143 (public
  sets with no licence stated count as published and usable); a stated licence still binds.
- **Labels are of unequal kind.** Some are cardiologist readings (PTB-XL, LUDB), some come from the
  ECG machine's own statements (KURIAS-ECG), some from hospital diagnosis codes (MIMIC-IV-ECG-Ext-ICD),
  some from another test (EchoNext: echocardiography). In the 2025 challenge data part of the Chagas labels were assumed
  from geography, as its paper says.
- **Recording set-ups differ.** Sampling rates in these tables run from 100 Hz to 10 kHz, lead sets
  from one lead to 15 or more, record lengths from 2 s to weeks. The ECGBench catalogue notes that
  IKEM stores 8 leads and that CODE-test and CODE-15% order the limb leads differently.

## Next

- Say what the data would be used for (pre-training, one diagnosis, wearable signals, images). The
  choice of rows follows from that.
- Before any download: read the licence and the access steps at the source, and re-check every row
  marked Search, Listing or Catalogue. A download of a public set would follow DEC-063 (public
  non-patient datasets get their own root).
