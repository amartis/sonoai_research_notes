# 2026-12-01

A list of public electrocardiogram (ECG, the recording of the heart's electrical activity) datasets,
made at the user's request by Claude (Fable 5.2). A general list: it is not tied to a project
dataset, a board task or a research epic, and it proposes no change to the project's work, which is
on ultrasound. Exploratory. No dataset was downloaded; only public record pages, record listings
and web-search results were read, all on 2026-12-01.

## Done

- Listed public ECG datasets in 14 tables by kind of recording (Tables 2 to 15, 228 rows; a
  few rows hold a group of sets), and 14 hubs and catalogues where such datasets live (Table 1).
  138 of the rows are on PhysioNet
  (physionet.org, a public repository of recorded body signals); a further 14 PhysioNet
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

| Dataset | Content, as the source states it | Version, year | Access class; licence | Size | Data DOI |
|---|---|---|---|---|---|
| [PTB-XL](https://physionet.org/content/ptb-xl/) | 21,799 12-lead ECGs of 10 s from 18,869 patients; 71 SCP-ECG statements (diagnosis, form, rhythm) by up to two cardiologists; recommended training and test splits | 1.0.3, 2022 | Open; CC BY 4.0 | 3.2 GB | [10.13026/6sec-a640](https://doi.org/10.13026/6sec-a640) |
| [PTB-XL+](https://physionet.org/content/ptb-xl-plus/) | Add-on to PTB-XL: ECG features, median beats or fiducial points from two commercial and one open-source algorithm; automatic diagnosis statements | 1.0.1, 2023 | Open; CC BY 4.0 | 2.2 GB | [10.13026/nqsf-pc74](https://doi.org/10.13026/nqsf-pc74) |
| [PTB Diagnostic ECG Database](https://physionet.org/content/ptbdb/) | 549 records from 290 subjects, 15 leads (12 standard and Frank XYZ); clinical summary per record | 1.0.0, 2004 | Open; ODC-By 1.0 | 1.8 GB | [10.13026/C28C71](https://doi.org/10.13026/C28C71) |
| [Chapman-Shaoxing and Ningbo: "A large scale 12-lead electrocardiogram database for arrhythmia study"](https://physionet.org/content/ecg-arrhythmia/) | 12-lead ECGs of 45,152 patients at 500 Hz; rhythm and other cardiovascular labels by experts; Chapman University, Shaoxing People's Hospital, Ningbo First Hospital | 1.0.0, 2022 | Open; CC BY 4.0 | 5.5 GB | [10.13026/92ks-sq55](https://doi.org/10.13026/92ks-sq55) |
| [MIMIC-IV-ECG](https://physionet.org/content/mimic-iv-ecg/) | About 800,000 12-lead ECGs of 10 s at 500 Hz from nearly 160,000 patients; can be linked to the MIMIC-IV clinical database; cardiologist report link where one exists | 1.0, 2023 | Open; ODbL 1.0 | 97.0 GB | [10.13026/b95v-ff39](https://doi.org/10.13026/b95v-ff39) |
| [MIMIC-IV-ECG Demo](https://physionet.org/content/mimic-iv-ecg-demo/) | 659 12-lead ECGs from 92 patients; a sample of MIMIC-IV-ECG | 0.1, 2022 | Open; ODbL 1.0 | 80 MB | [10.13026/cnhy-ra15](https://doi.org/10.13026/cnhy-ra15) |
| [MIMIC-IV-ECG-Ext-ICD](https://physionet.org/content/mimic-iv-ecg-ext-icd-labels/) | Labels only: emergency department and hospital discharge diagnoses linked to the MIMIC-IV-ECG records | 1.0.1, 2024 | Credentialed; PhysioNet Credentialed Health Data License 1.5.0 | 339 MB | [10.13026/bd2x-mf68](https://doi.org/10.13026/bd2x-mf68) |
| [MIMIC-IV-Ext-ECG-Glucose](https://physionet.org/content/mimic-iv-ext-ecg-glucose/) | Derived: 437,671 pairs of a blood glucose result and the nearest 12-lead ECG (within 240 minutes), 131,771 patients; quality tiers per pair | 1.0.0, 2026 | Credentialed; PhysioNet Credentialed Health Data License 1.5.0 | 317 MB | [10.13026/rxgc-at27](https://doi.org/10.13026/rxgc-at27) |
| [MIMIC-IV-Ext-MDS-ED](https://physionet.org/content/multimodal-emergency-benchmark/) | Derived from MIMIC-IV: first 1.5 hours after arrival at the emergency department (demographics, vital signs, laboratory results, ECG waveforms); 1,428 ICD-10 codes and 15 labels of deterioration, intensive care admission and death | 1.0.0, 2024 | Credentialed; PhysioNet Credentialed Health Data License 1.5.0 | 588 MB | [10.13026/fm1f-2558](https://doi.org/10.13026/fm1f-2558) |
| [Symile-MIMIC](https://physionet.org/content/symile-mimic/) | Derived from MIMIC-IV and MIMIC-CXR: 11,622 admissions, each with an ECG, a chest X-ray and up to 50 laboratory results | 1.0.0, 2025 | Credentialed; PhysioNet Credentialed Health Data License 1.5.0 | 34.4 GB | [10.13026/762h-qf80](https://doi.org/10.13026/762h-qf80) |
| [EchoNext](https://physionet.org/content/echonext/) | 100,000 12-lead ECGs at 250 Hz with a yes-or-no label of structural heart disease from echocardiography; Columbia University Irving Medical Center | 1.1.1, 2026 | Restricted; PhysioNet Restricted Health Data License 1.5.0 | 24.0 GB | [10.13026/2j37-ba56](https://doi.org/10.13026/2j37-ba56) |
| [KURIAS-ECG](https://physionet.org/content/kurias-ecg/) | 20,000 12-lead records, 2,000 for each of 10 Minnesota code categories; 147 ECG diagnoses coded in SNOMED CT and OMOP-CDM | 1.0, 2021 | Restricted; PhysioNet Restricted Health Data License 1.5.0 | 3.3 GB | [10.13026/ksw4-4y55](https://doi.org/10.13026/ksw4-4y55) |
| [PhysioNet/CinC Challenge 2020 (classification of 12-lead ECGs)](https://physionet.org/content/challenge-2020/) | Training sets from several sources: CPSC 2018 (6,877 recordings), an unused CPSC 2018 set (3,453), St Petersburg INCART, PTB, PTB-XL (21,837) and the Georgia 12-lead ECG Challenge Database (10,344 ECGs of 10 s at 500 Hz) | 1.0.2, 2022 | Open; CC BY 4.0 | 8.1 GB | [10.13026/m77n-sx13](https://doi.org/10.13026/m77n-sx13) |
| [PhysioNet/CinC Challenge 2021 (two-lead to twelve-lead ECGs)](https://physionet.org/content/challenge-2021/) | The Challenge 2020 sources plus the Chapman-Shaoxing and Ningbo source (45,152 ECGs) | 1.0.3, 2022 | Open; CC BY 4.0 | 13.6 GB | [10.13026/gt86-a263](https://doi.org/10.13026/gt86-a263) |
| [St Petersburg INCART 12-lead Arrhythmia Database](https://physionet.org/content/incartdb/) | 75 annotated 30-minute recordings cut from 32 Holter records; 12 leads at 257 Hz; beat annotations | 1.0.0, 2008 | Open; ODC-By 1.0 | 833 MB | [10.13026/C2V88N](https://doi.org/10.13026/C2V88N) |
| [Lobachevsky University Electrocardiography Database (LUDB)](https://physionet.org/content/ludb/) | 200 12-lead records of 10 s with boundaries and peaks of P waves, QRS complexes and T waves marked by cardiologists | 1.0.1, 2021 | Open; ODC-By 1.0 | 25 MB | [10.13026/wdhq-rs83](https://doi.org/10.13026/wdhq-rs83) |
| [Brugada-HUCA](https://physionet.org/content/brugada-huca/) | 363 12-lead recordings of 12 s at 100 Hz: 162 subjects with a Brugada syndrome diagnosis, 201 without; Hospital Universitario Central de Asturias, Spain | 2.0.0, 2026 | Open; CC BY-SA 4.0 | 11 MB | [10.13026/5pfd-cs22](https://doi.org/10.13026/5pfd-cs22) |
| [Leipzig Heart Center ECG-Database](https://physionet.org/content/leipzig-heart-center-ecg/) | Children and adults with congenital heart defects: 12-lead and intracardiac recordings, 1,075.85 minutes, 113,924 annotated beats | 1.0.0, 2025 | Open; ODC-By 1.0 | 3.6 GB | [10.13026/2ha4-km43](https://doi.org/10.13026/2ha4-km43) |
| [Norwegian Endurance Athlete ECG Database](https://physionet.org/content/norwegian-athlete-ecg/) | 28 elite athletes, 10-s resting 12-lead ECGs; read by the machine algorithm and by one cardiologist | 1.0.0, 2022 | Open; CC BY 4.0 | 3 MB | [10.13026/863g-tm96](https://doi.org/10.13026/863g-tm96) |
| [STAFF III Database](https://physionet.org/content/staffiii/) | ECGs of 104 patients having a prolonged balloon inflation in a coronary artery (1995 to 1996) | 1.0.0, 2017 | Open; ODC-By 1.0 | 3.4 GB | [10.13026/C20P4H](https://doi.org/10.13026/C20P4H) |
| [Wilson Central Terminal ECG Database](https://physionet.org/content/wctecgdb/) | 540 ten-second segments from 92 patients; limb potentials, Wilson central terminal and unipolar chest leads recorded against the right leg | 1.0.1, 2019 | Open; ODC-By 1.0 | 321 MB | [10.13026/2mz7-3v18](https://doi.org/10.13026/2mz7-3v18) |
| [T-Wave Alternans Challenge Database](https://physionet.org/content/twadb/) | 100 multichannel records at 500 Hz: patients at risk of sudden cardiac death, healthy controls and synthetic cases with known T-wave alternans | 1.0.0, 2008 | Open; ODC-By 1.0 | 110 MB | [10.13026/C2B59B](https://doi.org/10.13026/C2B59B) |
| [MHD effect on 12-lead and 3-lead ECGs in MRI scanners](https://physionet.org/content/mhd-effect-ecg-mri/) | 12-lead and 3-lead ECGs recorded inside MRI scanners of 1 T to 7 T; manually annotated | 1.0.0, 2021 | Open; ODC-By 1.0 | 293 MB | [10.13026/7fxy-3653](https://doi.org/10.13026/7fxy-3653) |
| [ECGRDVQ (ranolazine, dofetilide, verapamil, quinidine)](https://physionet.org/content/ecgrdvq/) | Multi-channel ECGs of 22 healthy subjects in a 5-period crossover trial of four QT-prolonging drugs against placebo | 1.0.0, 2016 | Open; ODC-By 1.0 | 1.5 GB | [10.13026/C2HP45](https://doi.org/10.13026/C2HP45) |
| [ECGDMMLD (dofetilide, moxifloxacin, mexiletine, lidocaine, diltiazem)](https://physionet.org/content/ecgdmmld/) | ECGs of 22 healthy subjects in a 5-period crossover drug trial | 1.0.0, 2016 | Open; ODC-By 1.0 | 1.2 GB | [10.13026/C2D016](https://doi.org/10.13026/C2D016) |
| [CiPA ECG Validation Study](https://physionet.org/content/ecgcipa/) | Multi-channel ECGs of 60 subjects given ranolazine, verapamil, lopinavir with ritonavir, chloroquine, dofetilide or diltiazem | 1.0.0, 2018 | Open; ODC-By 1.0 | 3.3 GB | [10.13026/C2967M](https://doi.org/10.13026/C2967M) |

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

| Dataset | Content, as the source states it | Version, year | Access class; licence | Size | Data DOI |
|---|---|---|---|---|---|
| [MIT-BIH Arrhythmia Database](https://physionet.org/content/mitdb/) | 48 two-channel recordings of about 30 minutes from 47 subjects at 360 Hz; about 110,000 expert-reviewed beat annotations | 1.0.0, 2005 | Open; ODC-By 1.0 | 109 MB | [10.13026/dwn9-vt73](https://doi.org/10.13026/dwn9-vt73) |
| [MIT-BIH Arrhythmia Database P-Wave Annotations](https://physionet.org/content/pwave/) | Manually reviewed P-wave annotations for 12 recordings of the MIT-BIH Arrhythmia Database | 1.0.0, 2018 | Open; ODC-By 1.0 | 23 MB | [10.13026/6d61-fn14](https://doi.org/10.13026/6d61-fn14) |
| [MIT-BIH Supraventricular Arrhythmia Database](https://physionet.org/content/svdb/) | 78 half-hour recordings with supraventricular arrhythmias | 1.0.0, 1999 | Open; ODC-By 1.0 | 54 MB | [10.13026/C2V30W](https://doi.org/10.13026/C2V30W) |
| [MIT-BIH Malignant Ventricular Ectopy Database](https://physionet.org/content/vfdb/) | 22 half-hour recordings with sustained ventricular tachycardia, flutter or fibrillation | 1.0.0, 1999 | Open; ODC-By 1.0 | 35 MB | [10.13026/C22P44](https://doi.org/10.13026/C22P44) |
| [CU Ventricular Tachyarrhythmia Database](https://physionet.org/content/cudb/) | 35 eight-minute recordings with sustained ventricular tachycardia, flutter or fibrillation | 1.0.0, 2007 | Open; ODC-By 1.0 | 7 MB | [10.13026/C2X59M](https://doi.org/10.13026/C2X59M) |
| [MIT-BIH Normal Sinus Rhythm Database](https://physionet.org/content/nsrdb/) | 18 long-term recordings of subjects with no significant arrhythmia | 1.0.0, 1999 | Open; ODC-By 1.0 | 611 MB | [10.13026/C2NK5R](https://doi.org/10.13026/C2NK5R) |
| [Recordings excluded from the NSR DB](https://physionet.org/content/excluded/) | Recordings left out of the MIT-BIH Normal Sinus Rhythm Database because of low-grade arrhythmias | 1.0.0, 1999 | Open; ODC-By 1.0 | 38 MB | [10.13026/C2W88Z](https://doi.org/10.13026/C2W88Z) |
| [MIT-BIH Long-Term ECG Database](https://physionet.org/content/ltdb/) | 7 recordings of 14 to 22 hours with manually reviewed beat annotations | 1.0.0, 1999 | Open; ODC-By 1.0 | 215 MB | [10.13026/C2KS3F](https://doi.org/10.13026/C2KS3F) |
| [MIT-BIH Atrial Fibrillation Database](https://physionet.org/content/afdb/) | 25 long-term recordings of subjects with atrial fibrillation, mostly paroxysmal | 1.0.0, 2000 | Open; ODC-By 1.0 | 635 MB | [10.13026/C2MW2D](https://doi.org/10.13026/C2MW2D) |
| [Long Term AF Database](https://physionet.org/content/ltafdb/) | 84 two-lead recordings at 128 Hz, typically 24 to 25 hours, of subjects with paroxysmal or sustained atrial fibrillation | 1.0.0, 2008 | Open; ODC-By 1.0 | 3.6 GB | [10.13026/C2QG6Q](https://doi.org/10.13026/C2QG6Q) |
| [PAF Prediction Challenge Database](https://physionet.org/content/afpdb/) | Two-channel recordings made for the 2001 challenge on predicting paroxysmal atrial fibrillation | 1.0.0, 2001 | Open; ODC-By 1.0 | 201 MB | [10.13026/C2H59W](https://doi.org/10.13026/C2H59W) |
| [AF Termination Challenge Database](https://physionet.org/content/aftdb/) | Two-channel recordings made for the 2004 challenge on spontaneous termination of atrial fibrillation | 1.0.0, 2004 | Open; ODC-By 1.0 | 3 MB | [10.13026/C2CC7Z](https://doi.org/10.13026/C2CC7Z) |
| [European ST-T Database](https://physionet.org/content/edb/) | 90 annotated excerpts of ambulatory recordings from 79 subjects; ST and T-wave changes | 1.0.0, 2009 | Open; ODC-By 1.0 | 488 MB | [10.13026/C2D59Z](https://doi.org/10.13026/C2D59Z) |
| [Long Term ST Database](https://physionet.org/content/ltstdb/) | 86 long recordings of 80 subjects with ischaemic and non-ischaemic ST episodes | 1.0.0, 2000 | Open; ODC-By 1.0 | 10.2 GB | [10.13026/C2G01T](https://doi.org/10.13026/C2G01T) |
| [MIT-BIH ST Change Database](https://physionet.org/content/stdb/) | 28 recordings, most from exercise stress tests, with ST depression or elevation | 1.0.0, 1999 | Open; ODC-By 1.0 | 44 MB | [10.13026/C2ZW2H](https://doi.org/10.13026/C2ZW2H) |
| [Sudden Cardiac Death Holter Database](https://physionet.org/content/sddb/) | 23 complete Holter recordings of patients with a sustained ventricular tachyarrhythmia, most with cardiac arrest | 1.0.0, 2004 | Open; ODC-By 1.0 | 1.2 GB | [10.13026/C2W306](https://doi.org/10.13026/C2W306) |
| [BIDMC Congestive Heart Failure Database](https://physionet.org/content/chfdb/) | Long-term recordings of 15 subjects with severe congestive heart failure | 1.0.0, 2000 | Open; ODC-By 1.0 | 811 MB | [10.13026/C29G60](https://doi.org/10.13026/C29G60) |
| [MIT-BIH Noise Stress Test Database](https://physionet.org/content/nstdb/) | 12 half-hour ECG recordings and 3 half-hour recordings of typical ambulatory noise | 1.0.0, 1999 | Open; ODC-By 1.0 | 71 MB | [10.13026/C2HS3T](https://doi.org/10.13026/C2HS3T) |
| [MIT-BIH ECG Compression Test Database](https://physionet.org/content/cdb/) | 168 short recordings of 20.48 s chosen to be hard for compression methods | 1.0.0, 1999 | Open; ODC-By 1.0 | 3 MB | [10.13026/C2QP41](https://doi.org/10.13026/C2QP41) |
| [QT Database](https://physionet.org/content/qtdb/) | Over 100 fifteen-minute two-lead recordings with onset, peak and end marks of P, QRS, T and U waves for 30 to 50 beats each | 1.0.0, 1999 | Open; ODC-By 1.0 | 87 MB | [10.13026/C24K53](https://doi.org/10.13026/C24K53) |
| [BUT PDB (P-wave annotations)](https://physionet.org/content/but-pdb/) | 50 two-lead records of 2 minutes taken from three other databases, with P-wave peaks marked by two experts | 1.0.0, 2021 | Open; CC BY 4.0 | 7 MB | [10.13026/br83-z194](https://doi.org/10.13026/br83-z194) |
| [BUT QDB (ECG quality)](https://physionet.org/content/butqdb/) | 18 long-term single-lead recordings with accelerometer data from 15 subjects in free living; signal quality annotations | 1.0.0, 2020 | Open; CC BY 4.0 | 4.5 GB | [10.13026/qcnm-a155](https://doi.org/10.13026/qcnm-a155) |
| [Icentia11k](https://physionet.org/content/icentia11k-continuous-ecg/) | Continuous single-lead ECG at 250 Hz for up to 2 weeks from 11 thousand patients; 2 billion beats labelled for beat type and rhythm | 1.0, 2022 | Open; CC BY-NC-SA 4.0 | 1.2 TB | [10.13026/dxjr-s643](https://doi.org/10.13026/dxjr-s643) |
| [SHDB-AF (Saitama Heart Database Atrial Fibrillation)](https://physionet.org/content/shdb-af/) | 128 Holter recordings from 122 subjects with paroxysmal atrial fibrillation, Japan; 98 recordings have beat-level rhythm annotations | 1.0.1, 2025 | Open; ODC-By 1.0 | 8.9 GB | [10.13026/f5mp-gx65](https://doi.org/10.13026/f5mp-gx65) |
| [CPSC 2021 (4th China Physiological Signal Challenge)](https://physionet.org/content/cpsc2021/) | Dynamic (ambulatory) ECG records with the onset and end of atrial fibrillation episodes marked | 1.0.0, 2021 | Open; CC BY 4.0 | 1.4 GB | [10.13026/h37m-r024](https://doi.org/10.13026/h37m-r024) |
| [PhysioNet/CinC Challenge 2017 (AF from a short single-lead ECG)](https://physionet.org/content/challenge-2017/) | Training set of 8,528 single-lead recordings of 9 s to about 60 s; four classes: normal, atrial fibrillation, other rhythm, too noisy | 1.0.0, 2017 | Open; ODC-By 1.0 | 1 MB | [10.13026/d3hm-sf11](https://doi.org/10.13026/d3hm-sf11) |
| [Noise Holter Database](https://physionet.org/content/noise-holter-database/) | 258 two-lead Holter recordings from distinct subjects with several arrhythmias and real ambulatory noise | 1.0.0, 2026 | Open; ODC-By 1.0 | 97 MB | [10.13026/cwtc-q119](https://doi.org/10.13026/cwtc-q119) |
| [MUSIC (Sudden Cardiac Death in Chronic Heart Failure)](https://physionet.org/content/music-sudden-cardiac-death/) | 992 patients with chronic heart failure: a resting ECG, a 24-hour Holter recording and outcomes (sudden cardiac death, pump failure death) over a median of 44 months | 1.0.1, 2025 | Open; ODbL 1.0 | 96.9 GB | [10.13026/fa8p-he52](https://doi.org/10.13026/fa8p-he52) |
| [SHAREE (Smart Health for Assessing the Risk of Events via ECG)](https://physionet.org/content/shareedb/) | 24-hour Holter recordings of 139 patients with hypertension | 1.0.0, 2015 | Open; ODC-By 1.0 | 4.4 GB | [10.13026/C2RC7C](https://doi.org/10.13026/C2RC7C) |
| [ECG Fragment Database for the Exploration of Dangerous Arrhythmia](https://physionet.org/content/ecg-fragment-high-risk-label/) | Derived: 2-second fragments from the MIT-BIH Malignant Ventricular Ectopy Database grouped by threat to life | 1.0.0, 2022 | Open; ODC-By 1.0 | 6 MB | [10.13026/wy7j-pw36](https://doi.org/10.13026/wy7j-pw36) |
| [VitalDB Arrhythmia Database](https://physionet.org/content/vitaldb-arrhythmia/) | 734,528 s of ECG during surgery from 482 patients; over 660,000 beats labelled in four beat types and 10 rhythm classes, checked by anaesthesiologists | 1.0.0, 2026 | Open; CC BY 4.0 | 22 MB | [10.13026/cprk-3z36](https://doi.org/10.13026/cprk-3z36) |
| [AHA Database Sample Excluded Record](https://physionet.org/content/ahadb/) | Two signals derived from one recording that was left out of the AHA Database; not the AHA Database itself | 1.0.0, 2003 | Open; ODC-By 1.0 | 10 MB | [10.13026/C27P4P](https://doi.org/10.13026/C27P4P) |
| [ANSI/AAMI EC13 Test Waveforms](https://physionet.org/content/aami-ec13/) | Synthetic and real waveforms for testing ECG monitors | 1.0.0, 2003 | Open; ODC-By 1.0 | 1 MB | [10.13026/C2WC7M](https://doi.org/10.13026/C2WC7M) |
| [ECG-ID Database](https://physionet.org/content/ecgiddb/) | 310 lead I recordings of 20 s at 500 Hz from 90 persons | 1.0.0, 2014 | Open; ODC-By 1.0 | 13 MB | [10.13026/C2J01F](https://doi.org/10.13026/C2J01F) |
| [PhysioNet/CinC Challenge 2011 (quality of ECGs collected with mobile phones)](https://physionet.org/content/challenge-2011/) | Data for judging whether an ECG recorded with a mobile phone is of diagnostic quality (content not read) | 1.0.0, 2011 | Open; ODC-By 1.0 | 1 MB | none listed |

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

| Dataset | Content, as the source states it | Version, year | Access class; licence | Size | Data DOI |
|---|---|---|---|---|---|
| [MIMIC-III Waveform Database](https://physionet.org/content/mimic3wdb/) | 67,830 record sets of about 30,000 intensive care patients; bedside monitor waveforms (typically ECG, arterial pressure, respiration, PPG) and numerics | 1.0, 2020 | Open; ODbL 1.0 | 7.4 TB | [10.13026/gs83-bd50](https://doi.org/10.13026/gs83-bd50) |
| [MIMIC-III Waveform Database Matched Subset](https://physionet.org/content/mimic3wdb-matched/) | 22,317 waveform records of 10,282 intensive care patients that can be linked to the MIMIC-III clinical records | 1.0, 2020 | Open; ODbL 1.0 | 2.6 TB | [10.13026/v217-zr73](https://doi.org/10.13026/v217-zr73) |
| [MIMIC-IV Waveform Database](https://physionet.org/content/mimic4wdb/) | First release: 200 records from 198 intensive care patients; ECG, PPG, respiration and blood pressure waveforms | 0.1.0, 2022 | Open; ODbL 1.0 | 13.7 GB | [10.13026/6269-ws81](https://doi.org/10.13026/6269-ws81) |
| [MIMIC Database (the first MIMIC)](https://physionet.org/content/mimicdb/) | Bedside monitor recordings of intensive care patients; ECG recorded at 500 Hz | 1.0.0, 2000 | Open; ODC-By 1.0 | 25.2 GB | [10.13026/C2JS34](https://doi.org/10.13026/C2JS34) |
| [MGH/MF Waveform Database](https://physionet.org/content/mghdb/) | Recordings of 250 patients in critical care units, operating rooms and catheterisation laboratories; ECG and haemodynamic waveforms, 12 to 86 minutes each | 1.0.0, 2002 | Open; ODC-By 1.0 | 4.5 GB | [10.13026/C26K5Q](https://doi.org/10.13026/C26K5Q) |
| [VitalDB](https://physionet.org/content/vitaldb/) | 6,388 surgical cases with 486,451 waveform and numeric tracks from operating room monitors, with clinical and laboratory parameters | 1.0.0, 2022 | Open; CC BY 4.0 | 102.5 GB | [10.13026/w758-nw21](https://doi.org/10.13026/w758-nw21) |
| [Barcelona surgical intensive care signals](https://physionet.org/content/barcelona-sicu-signals/) | 4,349 recordings, about 20,500 hours, from bedside monitors over twelve months; ECG at up to 500 Hz | 1.0.0, 2026 | Open; CC BY 4.0 | 86.1 GB | [10.13026/fvrf-2v41](https://doi.org/10.13026/fvrf-2v41) |
| [MC-MED (Multimodal Clinical Monitoring in the Emergency Department)](https://physionet.org/content/mc-med/) | 118,385 adult emergency department visits (2020 to 2022): monitored vital signs, ECG, PPG and respiration waveforms, orders, results and outcomes | 1.0.1, 2025 | Credentialed; PhysioNet Credentialed Health Data License 1.5.0 | 515.4 GB | [10.13026/xgx1-7x47](https://doi.org/10.13026/xgx1-7x47) |
| [ALOTT (Alarms, Outcomes Telemetry with Timing)](https://physionet.org/content/alott/) | Telemetry waveforms (ECG, oxygen saturation) at 60 to 240 Hz from 270 beds and over 15,000 admissions, linked to hospital record data | 1.0.0, 2025 | Restricted; PhysioNet Restricted Health Data License 1.5.0 | 2.6 TB | [10.13026/46e5-hh23](https://doi.org/10.13026/46e5-hh23) |
| [VTaC (ventricular tachycardia alarms)](https://physionet.org/content/vtac/) | Over 5,000 monitor alarms for ventricular tachycardia labelled true or false by at least two annotators; over 17,000 waveform recordings with at least two ECG leads | 1.1, 2026 | Open; CC BY-SA 4.0 | 19.3 GB | [10.13026/z4f3-1f07](https://doi.org/10.13026/z4f3-1f07) |
| [PhysioNet/CinC Challenge 2015 (false arrhythmia alarms in the ICU)](https://physionet.org/content/challenge-2015/) | Data for reducing false arrhythmia alarms in the intensive care unit (content not read) | 1.0.0, 2015 | Open; ODC-By 1.0 | 1 MB | [10.13026/xxnk-d535](https://doi.org/10.13026/xxnk-d535) |
| [PhysioNet/CinC Challenge 2014 (heart beats in multimodal data)](https://physionet.org/content/challenge-2014/) | Long-term bedside monitor data with ECG and other signals, for locating heart beats | 1.0.0, 2014 | Open; ODC-By 1.0 | 1 MB | none listed |
| [PhysioNet/CinC Challenge 2010 (Mind the Gap)](https://physionet.org/content/challenge-2010/) | Multiparameter recordings (ECG, blood pressure, respiration) with gaps to fill | 1.0.0, 2010 | Open; ODC-By 1.0 | 1 MB | none listed |
| [PhysioNet/CinC Challenge 2009 (acute hypotensive episodes)](https://physionet.org/content/challenge-2009/) | Intensive care records from MIMIC II; ECG and arterial pressure at 125 Hz | 1.0.0, 2009 | Open; ODC-By 1.0 | 1 MB | none listed |
| [Kingston ICU AF Dataset](https://physionet.org/content/kingston-icu-af/) | 596 labelled 10-s ECGs from intensive care monitors: 99 atrial fibrillation or flutter, 497 sinus rhythm | 1.0.0, 2026 | Restricted; PhysioNet Restricted Health Data License 1.5.0 | 23 MB | [10.13026/gkqx-je58](https://doi.org/10.13026/gkqx-je58) |
| [CHARIS database](https://physionet.org/content/charisdb/) | ECG, arterial pressure and intracranial pressure of patients with traumatic brain injury | 1.0.0, 2017 | Open; ODC-By 1.0 | 1.8 GB | [10.13026/C24G6F](https://doi.org/10.13026/C24G6F) |
| [I-CARE (International Cardiac Arrest Research consortium)](https://physionet.org/content/i-care/) | Continuous EEG and ECG of comatose patients after cardiac arrest from seven hospitals, with outcome | 2.1, 2023 | Open; CC BY-NC-SA 4.0 | 1.7 TB | [10.13026/sd64-2856](https://doi.org/10.13026/sd64-2856) |
| [Preterm Infant Cardio-Respiratory Signals Database](https://physionet.org/content/picsdb/) | ECG and respiration of ten preterm infants in a neonatal intensive care unit | 1.0.0, 2017 | Open; ODC-By 1.0 | 1.7 GB | [10.13026/C2QQ2M](https://doi.org/10.13026/C2QQ2M) |
| [BIDMC PPG and Respiration Dataset](https://physionet.org/content/bidmc/) | ECG, PPG and respiration signals taken from the MIMIC II matched waveform database, with manual breath annotations | 1.0.0, 2018 | Open; ODC-By 1.0 | 218 MB | [10.13026/C2208R](https://doi.org/10.13026/C2208R) |

ICU: intensive care unit. PPG: photoplethysmogram (the light-based pulse signal). EEG:
electroencephalogram. On other hosts: atrial fibrillation labels for ECGs of the MIMIC-III matched
subset ([10.6084/m9.figshare.12149091.v1](https://doi.org/10.6084/m9.figshare.12149091.v1), CC BY
4.0, API); "Electrocardiography and vital signs recorded in patients with subarachnoid hemorrhage"
(Dryad, [10.5061/dryad.rfj6q57kw](https://doi.org/10.5061/dryad.rfj6q57kw), 2024, Listing).

### ECG with other body signals: wearables, exercise, stress

**Table 7. Datasets on PhysioNet that record ECG together with other signals, or with a wearable
device. Version, year, access class, licence, size and DOI are from the PhysioNet project list read
on 2026-12-01 (check class: API).**

| Dataset | Content, as the source states it | Version, year | Access class; licence | Size | Data DOI |
|---|---|---|---|---|---|
| [CEBS (ECG, breathing and seismocardiograms)](https://physionet.org/content/cebsdb/) | ECG, breathing and seismocardiogram of 20 healthy volunteers | 1.0.0, 2014 | Open; ODC-By 1.0 | 2.9 GB | [10.13026/C2KW23](https://doi.org/10.13026/C2KW23) |
| [EPHNOGRAM](https://physionet.org/content/ephnogram/) | ECG and heart sound recorded together in 24 healthy adults during 30-minute stress tests | 1.0.0, 2021 | Open; ODC-By 1.0 | 11.3 GB | [10.13026/kr2z-1881](https://doi.org/10.13026/kr2z-1881) |
| [Wrist PPG During Exercise](https://physionet.org/content/wrist/) | Wrist PPG with motion sensors during walking, running and cycling; chest ECG as reference | 1.0.0, 2017 | Open; ODC-By 1.0 | 52 MB | [10.13026/C2PQ1X](https://doi.org/10.13026/C2PQ1X) |
| [Pulse Transit Time PPG Dataset](https://physionet.org/content/pulse-transit-time-ppg/) | 66 records from 22 healthy subjects in 3 activities: PPG at several body sites, motion sensors and annotated ECG | 1.1.0, 2022 | Open; ODbL 1.0 | 3.1 GB | [10.13026/338y-cd69](https://doi.org/10.13026/338y-cd69) |
| [BUT PPG](https://physionet.org/content/butppg/) | 3,888 smartphone PPG recordings of 10 s with ECG for the reference heart rate | 2.0.0, 2024 | Open; CC BY 4.0 | 213 MB | [10.13026/gxwp-p940](https://doi.org/10.13026/gxwp-p940) |
| [BUT CGM](https://physionet.org/content/but-cgm/) | 60 healthy active people for about 10 days in free living: glucose monitor, single-lead ECG, accelerometer, food log, exercise test | 1.0.0, 2026 | Open; CC BY 4.0 | 65.0 GB | [10.13026/x1th-e567](https://doi.org/10.13026/x1th-e567) |
| [Stress Recognition in Automobile Drivers](https://physionet.org/content/drivedb/) | ECG, muscle activity, skin conductance and respiration of healthy volunteers driving a set route; 18 records | 1.0.0, 2008 | Open; ODC-By 1.0 | 114 MB | [10.13026/C2SG6B](https://doi.org/10.13026/C2SG6B) |
| [ECG, skin conductance and respiration from spider-fearful individuals](https://physionet.org/content/ecg-spider-clip/) | 57 subjects watching spider video clips; raw ECG, skin conductance and respiration at 100 Hz | 1.0.0, 2020 | Open; ODC-By 1.0 | 1.2 GB | [10.13026/kc0e-6a32](https://doi.org/10.13026/kc0e-6a32) |
| [ScientISST MOVE](https://physionet.org/content/scientisst-move-biosignals/) | 17 healthy volunteers in everyday activities; ECG, PPG, skin conductance and muscle activity from three wearable devices | 1.0.1, 2024 | Open; CC BY 4.0 | 469 MB | [10.13026/0ppk-ha30](https://doi.org/10.13026/0ppk-ha30) |
| [Simultaneous physiological measurements with five devices](https://physionet.org/content/simultaneous-measurements/) | 13 healthy adults measured with five devices at once at rest, walking and in a cognitive test | 1.0.2, 2023 | Open; CC BY 4.0 | 1.8 GB | [10.13026/ddzr-dw82](https://doi.org/10.13026/ddzr-dw82) |
| [Wearable signals during exercise in frailty](https://physionet.org/content/wearable-exercise-frailty/) | Single-lead ECG and acceleration of 80 elderly frail patients in exercise tests after open-heart surgery | 1.0.0, 2022 | Open; CC BY-NC-SA 4.0 | 2.7 GB | [10.13026/vcjs-5p09](https://doi.org/10.13026/vcjs-5p09) |
| [SensSmartTech](https://physionet.org/content/senssmarttech/) | 338 recordings of 30 s from 32 healthy volunteers: 4 ECG channels, heart sound, PPG and accelerometer | 1.0.0, 2024 | Open; CC BY 4.0 | 813 MB | [10.13026/z1de-fn10](https://doi.org/10.13026/z1de-fn10) |
| [SCG-RHC](https://physionet.org/content/scg-rhc-wearable-database/) | 73 patients: chest-patch ECG and seismocardiogram recorded during right heart catheterisation | 1.0.0, 2023 | Open; ODC-By 1.0 | 12.5 GB | [10.13026/0mb3-4c08](https://doi.org/10.13026/0mb3-4c08) |
| [Auricle](https://physionet.org/content/auricle/) | 70 participants, 28 with heart failure: ECG, PPG at two sites, seismocardiogram, stethoscope and in-ear audio, blood pressure | 1.0.1, 2026 | Open; ODC-By 1.0 | 16.2 GB | [10.13026/9kme-d575](https://doi.org/10.13026/9kme-d575) |
| [HeartCycle](https://physionet.org/content/heartcycle/) | 17 healthy volunteers: impedance cardiography with echocardiography, PPG, heart sounds and ECG | 1.0.0, 2025 | Open; ODC-By 1.0 | 2.5 GB | [10.13026/1cma-6q61](https://doi.org/10.13026/1cma-6q61) |
| [Finger - PIP Database](https://physionet.org/content/finger-pip-database/) | ECG, PPG and two pressure sensors on the finger at 10 kHz in healthy adults | 1.0.0, 2026 | Open; ODC-By 1.0 | 4.1 GB | [10.13026/ehmy-z007](https://doi.org/10.13026/ehmy-z007) |
| [CardioWave-Portable](https://physionet.org/content/cardiowave-portable/) | 3,849 records of 24 s from 977 adults: single-lead ECG and PPG from a card-type device with cuff blood pressure | 1.0.0, 2026 | Credentialed; PhysioNet Credentialed Health Data License 1.5.0 | 386 MB | [10.13026/0q3c-8h90](https://doi.org/10.13026/0q3c-8h90) |
| [ECG-capable smartwatches](https://physionet.org/content/ecg-capable-smartwatches/) | 900 records: four smartwatch models and a reference electrocardiograph recording signals from a patient simulator | 1.0.1, 2026 | Open; CC BY-NC-SA 4.0 | 41 MB | [10.13026/rs30-nm12](https://doi.org/10.13026/rs30-nm12) |
| [QoL_Stress](https://physionet.org/content/qol-stress/) | 66 healthy adults: 132 single-lead ECG scans of 30 s at 250 Hz from a wrist device, skin conductance, stress questionnaires | 1.1.0, 2026 | Open; CC BY 4.0 | 11 MB | [10.13026/bypw-kr06](https://doi.org/10.13026/bypw-kr06) |
| [tOLIet](https://physionet.org/content/tollet/) | 149 recordings from 86 individuals: single-lead ECG from the thighs through a toilet seat, with a 12-lead reference | 1.0.1, 2026 | Open; CC BY 4.0 | 545 MB | [10.13026/z36n-vk32](https://doi.org/10.13026/z36n-vk32) |
| [Motion Artifact Contaminated ECG Database](https://physionet.org/content/macecgdb/) | Short ECGs of one healthy man during physical activities | 1.0.0, 2015 | Open; ODC-By 1.0 | 1 MB | [10.13026/C2JP4G](https://doi.org/10.13026/C2JP4G) |
| [Fantasia Database](https://physionet.org/content/fantasia/) | 20 young and 20 elderly healthy subjects, 120 minutes of ECG and respiration at rest | 1.0.0, 2003 | Open; ODC-By 1.0 | 307 MB | [10.13026/C2RG61](https://doi.org/10.13026/C2RG61) |
| [Autonomic Aging](https://physionet.org/content/autonomic-aging-cardiovascular/) | Resting ECG and continuous blood pressure of 1,121 healthy volunteers (the short description says 1,104) | 1.0.0, 2021 | Open; ODbL 1.0 | 6.3 GB | [10.13026/mwad-va85](https://doi.org/10.13026/mwad-va85) |
| [Physiologic Response to Changes in Posture](https://physionet.org/content/prcp/) | Ten healthy subjects during tilt and standing up | 1.0.0, 2016 | Open; ODC-By 1.0 | 57 MB | [10.13026/C2PC7R](https://doi.org/10.13026/C2PC7R) |
| [Cerebral Vasoregulation in Elderly with Stroke](https://physionet.org/content/cves/) | 60 subjects after stroke and 60 controls: ECG and other waveforms during tasks and 24-hour ECG | 1.0.0, 2018 | Open; ODC-By 1.0 | 186.7 GB | [10.13026/C2DW96](https://doi.org/10.13026/C2DW96) |
| [Working memory in presence of music](https://physionet.org/content/multimodal-nback-music/) | 11 participants in a memory task: ECG with skin conductance, respiration, PPG and other signals | 1.0.0, 2025 | Open; ODC-By 1.0 | 1.7 GB | [10.13026/gr11-3d06](https://doi.org/10.13026/gr11-3d06) |
| [Respiratory and heart rate monitoring (aeration study)](https://physionet.org/content/respiratory-heartrate-dataset/) | 20 subjects: respiratory pressure and flow with ECG and heart-rate belt | 1.0.0, 2024 | Open; CC BY 4.0 | 5.7 GB | [10.13026/cpeg-7b46](https://doi.org/10.13026/cpeg-7b46) |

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

| Dataset | Content, as the source states it | Version, year | Access class; licence | Size | Data DOI |
|---|---|---|---|---|---|
| [Apnea-ECG Database](https://physionet.org/content/apnea-ecg/) | 70 single ECG records of about 7 to 10 hours (35 learning, 35 test) with apnoea annotations by human experts | 1.0.0, 2000 | Open; ODC-By 1.0 | 609 MB | [10.13026/C23W2R](https://doi.org/10.13026/C23W2R) |
| [MIT-BIH Polysomnographic Database](https://physionet.org/content/slpdb/) | Sleep recordings of 18 subjects with ECG, EEG, respiration and other signals | 1.0.0, 1999 | Open; ODC-By 1.0 | 663 MB | [10.13026/3p18-8q66](https://doi.org/10.13026/3p18-8q66) |
| [St. Vincent's University Hospital / UCD Sleep Apnea Database](https://physionet.org/content/ucddb/) | 25 full overnight sleep studies with a simultaneous three-channel Holter ECG | 1.0.0, 2007 | Open; ODC-By 1.0 | 1.4 GB | [10.13026/C26C7D](https://doi.org/10.13026/C26C7D) |
| [CAP Sleep Database](https://physionet.org/content/capslpdb/) | 108 sleep studies; ECG among the channels | 1.0.0, 2012 | Open; ODC-By 1.0 | 43.1 GB | [10.13026/C2VC79](https://doi.org/10.13026/C2VC79) |
| [Haaglanden Medisch Centrum sleep staging database](https://physionet.org/content/hmc-sleep-staging/) | 151 whole-night sleep studies with EEG, eye, chin muscle and ECG channels | 1.1, 2022 | Open; CC BY 4.0 | 16.9 GB | [10.13026/t4w7-3k21](https://doi.org/10.13026/t4w7-3k21) |
| [NCH Sleep DataBank](https://physionet.org/content/nch-sleep/) | 3,984 sleep studies of 3,673 children (2017 to 2019) with clinical record data | 3.1.0, 2021 | Credentialed; PhysioNet Credentialed Health Data License 1.5.0 | 2.3 TB | [10.13026/m463-tb74](https://doi.org/10.13026/m463-tb74) |
| [PSG-IPA](https://physionet.org/content/psg-ipa/) | 20 sleep studies scored by 12 technologists; ECG among the channels | 1.0.0, 2026 | Open; CC BY 4.0 | 2.7 GB | [10.13026/7kvm-qe34](https://doi.org/10.13026/7kvm-qe34) |
| [Sleep Heart Health Study PSG Database](https://physionet.org/content/shhpsgdb/) | Sleep studies from the Sleep Heart Health Study; ECG among the signals | 1.0.0, 2003 | Open; ODC-By 1.0 | 98 MB | [10.13026/C2MK5F](https://doi.org/10.13026/C2MK5F) |
| [PhysioNet/CinC Challenge 2018 (You Snooze You Win)](https://physionet.org/content/challenge-2018/) | Sleep studies with EEG, ECG and other signals; arousal annotations | 1.0.0, 2018 | Open; ODC-By 1.0 | 286.2 GB | [10.13026/1q9b-ge17](https://doi.org/10.13026/1q9b-ge17) |
| [Comprehensive Polysomnography (CPS) Dataset](https://physionet.org/content/cps-dataset-sleep/) | Sleep studies with ECG among the channels | 1.0.0, 2024 | Credentialed; PhysioNet Credentialed Health Data License 1.5.0 | 121.0 GB | [10.13026/1949-4b29](https://doi.org/10.13026/1949-4b29) |

On other hosts: the Helsinki Kids 1K set, EEG and ECG at sleep onset of 1,032 subjects aged 6 months
to 16 years ([zenodo.org/records/17138539](https://zenodo.org/records/17138539), CC BY 4.0, 6.6 GB,
API); ISRUC-Sleep, sleep studies of 100 subjects plus two smaller groups of 8 and 10, with one ECG
channel ([sleeptight.isr.uc.pt](https://sleeptight.isr.uc.pt/), Search). The large sleep cohorts are
in Table 14.

### Fetal ECG and animal ECG

**Table 10. Fetal and animal ECG datasets on PhysioNet. Version, year, access class, licence, size
and DOI are from the PhysioNet project list read on 2026-12-01 (check class: API).**

| Dataset | Content, as the source states it | Version, year | Access class; licence | Size | Data DOI |
|---|---|---|---|---|---|
| [Abdominal and Direct Fetal ECG Database](https://physionet.org/content/adfecgdb/) | 5 women in labour: four abdominal signals and a reference direct fetal ECG | 1.0.0, 2012 | Open; ODC-By 1.0 | 15 MB | [10.13026/C2RP4B](https://doi.org/10.13026/C2RP4B) |
| [Non-Invasive Fetal ECG Database](https://physionet.org/content/nifecgdb/) | 55 multichannel abdominal recordings of one subject from week 21 to 40 of pregnancy | 1.0.0, 2007 | Open; ODC-By 1.0 | 391 MB | [10.13026/C2X30H](https://doi.org/10.13026/C2X30H) |
| [Non-Invasive Fetal ECG Arrhythmia Database](https://physionet.org/content/nifeadb/) | 12 recordings with fetal arrhythmia and 14 with normal rhythm | 1.0.0, 2019 | Open; ODC-By 1.0 | 186 MB | [10.13026/C2CT0S](https://doi.org/10.13026/C2CT0S) |
| [NInFEA](https://physionet.org/content/ninfea/) | 60 entries from 39 pregnant women (weeks 21 to 27): 27 electrophysiological channels at 2,048 Hz, fetal Doppler and maternal respiration | 1.0.0, 2020 | Open; ODC-By 1.0 | 2.1 GB | [10.13026/393a-ky74](https://doi.org/10.13026/393a-ky74) |
| [OB-1 Fetal ECG Database](https://physionet.org/content/ob1db/) | Fetal scalp electrograms and uterine activity with beat annotations | 1.0.0, 2012 | Open; ODC-By 1.0 | 41 MB | [10.13026/C2D30V](https://doi.org/10.13026/C2D30V) |
| [Fetal ECG Synthetic Database](https://physionet.org/content/fecgsyndb/) | Simulated adult and non-invasive fetal ECG signals | 1.0.0, 2016 | Open; ODC-By 1.0 | 35.7 GB | [10.13026/C21P4T](https://doi.org/10.13026/C21P4T) |
| [PhysioNet/CinC Challenge 2013 (noninvasive fetal ECG)](https://physionet.org/content/challenge-2013/) | Non-invasive fetal ECG signals for locating fetal QRS complexes and estimating the QT interval | 1.0.0, 2013 | Open; ODC-By 1.0 | 1 MB | none listed |
| [PhysioZoo](https://physionet.org/content/physiozoo/) | Animal ECG (dogs, rabbits, mice) with corrected R-peak and quality annotations | 1.0.0, 2019 | Open; ODC-By 1.0 | 421 MB | [10.13026/p19w-dp86](https://doi.org/10.13026/p19w-dp86) |
| [Epicardial accelerometer data from canines and porcines](https://physionet.org/content/cardiac-accel-canine-porcine/) | Animal data: 289 recordings from 19 dogs and 27 pigs; heart-wall acceleration with ECG and ventricular pressure | 1.0.0, 2023 | Open; ODC-By 1.0 | 375 MB | [10.13026/hp2p-mz58](https://doi.org/10.13026/hp2p-mz58) |
| [Veterinary vital signs during general anaesthesia](https://physionet.org/content/veterinary-vitals-anesthesia/) | Animal data: arterial pressure and lead II ECG waveforms at 500 Hz during anaesthesia | 1.0.0, 2026 | Open; CC BY 4.0 | 685 MB | [10.13026/1s2v-wc36](https://doi.org/10.13026/1s2v-wc36) |

On other hosts: "Fetal electrocardiograms, direct and abdominal with reference heart beats
annotations", which includes a pregnancy part of 10 records of 20 minutes at 500 Hz
([10.6084/m9.figshare.10311029.v1](https://doi.org/10.6084/m9.figshare.10311029.v1), CC0, 0.2 GB,
API).

### Recordings inside the heart, body-surface mapping, and beat-interval sets

**Table 11. Electrophysiology datasets and sets that hold only beat intervals, on PhysioNet. Version,
year, access class, licence, size and DOI are from the PhysioNet project list read on 2026-12-01
(check class: API).**

| Dataset | Content, as the source states it | Version, year | Access class; licence | Size | Data DOI |
|---|---|---|---|---|---|
| [Intracardiac Atrial Fibrillation Database](https://physionet.org/content/iafdb/) | Recordings inside the right atrium of 8 patients in atrial fibrillation or flutter, with 3 surface ECG leads | 1.0.0, 2003 | Open; ODC-By 1.0 | 108 MB | [10.13026/C23S33](https://doi.org/10.13026/C23S33) |
| [ARGO](https://physionet.org/content/argo/) | 9 patients with ventricular tachycardia after infarction: 1,962 entries of electrograms from inside the heart, 12-lead ECGs and mapping data, annotated by three experts | 1.0.0, 2026 | Open; CC BY-NC-SA 4.0 | 397 MB | [10.13026/afxd-9424](https://doi.org/10.13026/afxd-9424) |
| [PhysioNet/CinC Challenge 2007 (ECG imaging of myocardial infarction)](https://physionet.org/content/challenge-2007/) | Body-surface ECG data with torso geometry, compared against MRI | 1.0.0, 2007 | Open; ODC-By 1.0 | 1 MB | none listed |
| [CAST RR Interval Sub-Study Database](https://physionet.org/content/crisdb/) | Intervals between beats only, from Holter recordings of the Cardiac Arrhythmia Suppression Trial | 1.0.0, 2004 | Open; ODC-By 1.0 | 645 MB | [10.13026/gh3q-1k51](https://doi.org/10.13026/gh3q-1k51) |
| [Congestive Heart Failure RR Interval Database](https://physionet.org/content/chf2db/) | Beat annotations only, for 29 long-term recordings; no ECG waveform | 1.0.0, 2003 | Open; ODC-By 1.0 | 7 MB | [10.13026/C2F598](https://doi.org/10.13026/C2F598) |
| [Normal Sinus Rhythm RR Interval Database](https://physionet.org/content/nsr2db/) | Beat annotations only, for 54 long-term recordings; no ECG waveform | 1.0.0, 2003 | Open; ODC-By 1.0 | 12 MB | [10.13026/r43m-7x19](https://doi.org/10.13026/r43m-7x19) |
| [Spontaneous Ventricular Tachyarrhythmia Database](https://physionet.org/content/mvtdb/) | 135 pairs of beat-interval series from implanted defibrillators in 78 subjects | 1.0, 2007 | Open; ODC-By 1.0 | 3 MB | [10.13026/C25K5D](https://doi.org/10.13026/C25K5D) |
| [Post-Ictal Heart Rate Oscillations in Partial Epilepsy](https://physionet.org/content/szdb/) | Heart rate after seizures in patients with partial epilepsy | 1.0.0, 1999 | Open; ODC-By 1.0 | 24 MB | [10.13026/C2QC72](https://doi.org/10.13026/C2QC72) |
| [Is the normal heart rate chaotic?](https://physionet.org/content/chaos-heart-rate/) | 15 beat-interval series of about 24 hours in health and disease | 1.0.0, 2008 | Open; ODbL 1.0 | 59 MB | [10.13026/hvnd-ex27](https://doi.org/10.13026/hvnd-ex27) |
| [RR interval time series from healthy subjects](https://physionet.org/content/rr-interval-healthy-subjects/) | Beat intervals from Holter recordings of healthy subjects; no ECG waveform | 1.0.0, 2021 | Open; CC BY 4.0 | 92 MB | [10.13026/c61a-z467](https://doi.org/10.13026/c61a-z467) |
| [Graded cycloergometer exercise testing](https://physionet.org/content/actes-cycloergometer-exercise/) | Beat intervals derived from a 12-lead ECG during exercise tests, with respiratory measures | 1.0.0, 2022 | Open; ODC-By 1.0 | 2 MB | [10.13026/x1f6-1q24](https://doi.org/10.13026/x1f6-1q24) |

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

14 more PhysioNet projects name ECG but are not ECG datasets in the first place (for
example eye tracking of people who read ECGs, EEG sets with an ECG channel, PPG sets, a heart sound
challenge, a magnetic heart recording, machine-written ECG reports as text). Each is given with its
access class and licence from the project list: [Eye Tracking Dataset for the 12-Lead Electrocardiogram Interpretation of Medical Practitioners and Students](https://physionet.org/content/eye-tracking-ecg/) (Open; ODbL 1.0); [MIMIC-III-Ext-PPG: A  PPG Benchmark Dataset for Cardiorespiratory Analysis](https://physionet.org/content/mimic-iii-ext-ppg/) (Credentialed; PhysioNet Credentialed Health Data License 1.5.0); [Siena Scalp EEG Database](https://physionet.org/content/siena-scalp-eeg/) (Open; CC BY 4.0); [Cerebromicrovascular Disease in Elderly with Diabetes](https://physionet.org/content/cded/) (Open; CC BY 4.0); [Cerebral Vasoregulation in Diabetes](https://physionet.org/content/cerebral-vasoreg-diabetes/) (Open; CC BY 4.0); [Behavioral and autonomic dynamics during propofol-induced unconsciousness](https://physionet.org/content/propofol-anesthesia-dynamics/) (Open; PhysioNet Contributor Review Health Data License 1.5.0); [Multimodal Physiological Indices During Surgery Under Anesthesia](https://physionet.org/content/multimodal-surgery-anesthesia/) (Restricted; PhysioNet Restricted Health Data License 1.5.0); [Multimodal Physiological Monitoring During Virtual Reality Piloting Tasks](https://physionet.org/content/virtual-reality-piloting/) (Restricted; PhysioNet Restricted Health Data License 1.5.0); [TARGET-MAP: Transcranial doppler AutoReGulation assessment of brain perfusion in nEurocritical patients for MAP optimization](https://physionet.org/content/target-map/) (Restricted; PhysioNet Restricted Health Data License 1.5.0); [OpenOximetry Repository](https://physionet.org/content/openox-repo/) (Restricted; PhysioNet Restricted Health Data License 1.5.0); [BigIdeasLab_STEP: Heart rate measurements captured by smartwatches for differing skin tones](https://physionet.org/content/bigideaslab-step-hr-smartwatch/) (Restricted; PhysioNet Restricted Health Data License 1.5.0); [Kiel Cardio Database](https://physionet.org/content/kiel-cardio/) (Open; CC BY-SA 4.0); [Classification of Heart Sound Recordings: The PhysioNet/Computing in Cardiology Challenge 2016](https://physionet.org/content/challenge-2016/) (Open; ODC-By 1.0); [MIMIC-IV-Ext Cardiac Disease](https://physionet.org/content/mimic-iv-ext-cardiac-disease/) (Credentialed; PhysioNet Credentialed Health Data License 1.5.0).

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
- **No licence stated.** For such a row the project reads the set as usable under [DEC-143](../../decisions/DEC-143-public-sets-no-licence-usable.md) (public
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
  marked Search, Listing or Catalogue. A download of a public set would follow [DEC-063](../../decisions/DEC-063-public-non-patient-datasets-root.md) (public
  non-patient datasets get their own root).
