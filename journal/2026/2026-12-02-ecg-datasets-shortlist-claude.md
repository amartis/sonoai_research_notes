# 2026-12-02

A shortlist of public ECG (electrocardiogram) datasets for training a neural network that diagnoses
or predicts disease. It is drawn from the list of 2026-12-01
([public ECG datasets](2026-12-01-public-ecg-datasets-claude.md), 228 rows in 14 tables). Written by
Claude (Fable 5.2) after the user stated that purpose on 2026-12-02, with no further detail yet.
Exploratory: a reading of the records fetched on 2026-12-01. No new source was read for this note,
no dataset was downloaded and no data file was opened. Not tied to a board task or a research epic.

## Summary

1. **The purpose splits by kind of label.** A set can teach a model only what its labels say.
   Three kinds occur: *ECG findings* (what a reader sees on the trace, such as atrial fibrillation or
   a bundle branch block), *confirmed disease* (a diagnosis fixed by another test or by the hospital
   record) and *outcomes* (an event after the recording, such as death). Most large open sets carry
   ECG findings only.
2. **Start set: five open sets, about 458,000 ECGs.** PTB-XL, the Chapman-Shaoxing and Ningbo set,
   CODE-15%, SPH and the acute coronary syndrome set (Table 1, rows 1 to 5). All five are a free
   download under CC BY 4.0 or CC0 (for SPH the licence is as the ECGBench catalogue reads it).
   Download size: 56.4 GB without SPH, whose size was not read.
3. **Confirmed disease is the scarce label.** Open: the acute coronary syndrome set (all patients
   had angiography) and two sets from Zhengzhou University (rows 9 and 10). With a signed agreement: EchoNext
   (structural heart disease from echocardiography). With PhysioNet credentialing: hospital
   discharge diagnoses for MIMIC-IV-ECG.
4. **Prediction needs follow-up.** Open sets with death and follow-up time: CODE-15% (first exam of
   each patient), SaMi-Trop (1,631 patients) and MUSIC (992 patients with heart failure).
5. **Whether the use is commercial decides which other sets can be used.** It is not decided; it is
   the first open question below.

## Observations

**Table 1. Public ECG datasets shortlisted for training a model that diagnoses or predicts disease.
Counts, licences and sizes are as the source records stated them on 2026-12-01. The last column
names the table of the list note of 2026-12-01 that holds the link and the check class of the row.**

| Row | Use | Dataset | Labels a model can learn from | Size of the set | Access; licence | Download size | Table in the list note |
|---|---|---|---|---|---|---|---|
| 1 | ECG findings | PTB-XL | 71 statements on diagnosis, wave form and rhythm, given by up to two cardiologists; recommended training and test splits | 21,799 records, 18,869 patients | Open; CC BY 4.0 | 3.2 GB | Table 2 |
| 2 | ECG findings | Chapman-Shaoxing and Ningbo | Rhythms and other cardiovascular conditions, labelled by experts | 45,152 patients | Open; CC BY 4.0 | 5.5 GB | Table 2 |
| 3 | ECG findings; outcome | CODE-15% | Six yes-or-no findings (first-degree AV block, right and left bundle branch block, sinus bradycardia, atrial fibrillation, sinus tachycardia); death and follow-up time for the first exam of each patient | 345,779 exams, 233,770 patients | Open; CC BY 4.0 | 46.3 GB | Table 3 |
| 4 | ECG findings | SPH (Shandong Provincial Hospital) | 44 primary statements and 15 modifiers of the AHA/ACC/HRS standard; 46.04% of records abnormal | 25,770 records, 24,666 patients | Open; CC BY 4.0 as the ECGBench catalogue reads it | Not read | Table 3 |
| 5 | Confirmed disease | ECG dataset for acute coronary syndrome prediction | Heart attack with and without ST elevation, unstable angina, occlusion myocardial infarction and infarct location; all patients had angiography; two physicians' readings as a benchmark | 19,955 recordings, 18,909 patients | Open; CC0 | 1.4 GB | Table 3 |
| 6 | ECG findings, more hospitals | PhysioNet/CinC Challenge 2021 bundle | Adds the Georgia set (10,344 ECGs) and CPSC 2018 (6,877 and 3,453 recordings); its other parts repeat rows 1 and 2 | See content | Open; CC BY 4.0 | 13.6 GB | Table 2 |
| 7 | Pre-training without labels; hospital diagnoses with credentialing | MIMIC-IV-ECG, with MIMIC-IV-ECG-Ext-ICD | The ECG set links cardiologist reports where they exist; the add-on gives emergency department and hospital discharge diagnoses per ECG | About 800,000 ECGs, nearly 160,000 patients | ECG set: open; ODbL 1.0. Add-on: credentialed; PhysioNet Credentialed Health Data License 1.5.0 | 97.0 GB and 339 MB | Table 2 |
| 8 | Confirmed disease | EchoNext | Structural heart disease yes or no, from echocardiography | 100,000 ECGs | Restricted (signed data use agreement); PhysioNet Restricted Health Data License 1.5.0 | 24.0 GB | Table 2 |
| 9 | Confirmed disease, heart function | Multimodal cardiac database, Zhengzhou University | A blood marker of heart strain (NT-proBNP), 20 echocardiography measurements and cardiac function class I to IV (NYHA) given by cardiologists; the examinations lie at most 5 days apart | 24,613 records, 23,236 patients | Open; CC BY 4.0 | 4.5 GB | Table 3 |
| 10 | Confirmed disease, children | ZZU pECG | 19 heart diseases of children (myocarditis, cardiomyopathy, congenital heart disease, Kawasaki disease and others); 3,516 records carry a disease diagnosis | 14,190 records, 11,643 children | Open; CC BY | 4.1 GB | Table 3 |
| 11 | Dangerous rhythms | ZZU-ZUA critical value database; ZZU-VADB | 15 types of critical arrhythmia checked by physicians; ventricular arrhythmia in six classes and 44 sub-classes with patient-level training, validation and test folds (6,623 positive, 4,844 negative recordings) | 20,126 records, 9,785 patients; 11,467 recordings, 4,345 patients | Open; CC BY 4.0 | 4.4 GB; 3.1 GB | Table 3 |
| 12 | Outcome (death) | SaMi-Trop | Death and follow-up time; all patients have chronic Chagas cardiomyopathy | First exam of 1,631 patients | Open; CC BY 4.0 | 0.3 GB | Table 3 |
| 13 | Outcome (cardiac death) | MUSIC | Sudden cardiac death and pump failure death over a median of 44 months; resting ECG and 24-hour Holter recording | 992 patients with chronic heart failure | Open; ODbL 1.0 | 96.9 GB | Table 4 |
| 14 | Outcome in the emergency department | MIMIC-IV-Ext-MDS-ED | 1,428 ICD-10 diagnosis codes and 15 labels of deterioration, intensive care admission and death, with the ECG of the first 1.5 hours | Not read | Credentialed; PhysioNet Credentialed Health Data License 1.5.0 | 588 MB | Table 2 |
| 15 | Held-out test | CODE-test | The six findings of row 3, labelled by cardiologists, residents and students | 827 tracings | Open; CC BY 4.0 | 0.2 GB | Table 3 |
| 16 | Largest set, by application | Harvard-Emory ECG Database | Labels from the ECG machine's program, hospital diagnosis codes, and expert over-reads from version 5.0 | Over 10 million ECGs, as papers state | Credentialed at BDSP; BDSP Credentialed Health Data License 1.5.0 | Not read | Table 14 |

AHA/ACC/HRS: American Heart Association, American College of Cardiology, Heart Rhythm Society.
AV block: delayed conduction between the upper and lower heart chambers. BDSP: Brain Data Science
Platform. CC BY: Creative Commons Attribution; CC0: public-domain dedication. CinC: Computing in
Cardiology. CPSC: China Physiological Signal Challenge. ICD-10: International Classification of
Diseases, 10th revision. ODbL: Open Database License. The 458,000 of the summary is the sum of the
record counts of rows 1 to 5 (21,799 + 45,152 + 345,779 + 25,770 + 19,955 = 458,455; for row 2 the
source gives patients, one record each in the ECGBench catalogue).

### Left out, and why

- **Small classic arrhythmia sets** (MIT-BIH Arrhythmia Database, 48 recordings, and the like in
  Table 4 of the list note): too few patients to train on; still the usual test sets for beat
  detection.
- **Non-commercial sets**: Icentia11k (11 thousand patients of long single-lead recordings, CC
  BY-NC-SA 4.0, 1.2 TB), IKEM (98,130 ECGs, non-commercial as the ECGBench catalogue reads it; its
  labels were not read) and I-CARE. They come back in if the use is non-commercial.
- **KURIAS-ECG** (20,000 records, restricted): its diagnoses come from the ECG machine's own
  statements, a weaker label than rows 1 to 5.
- **Sets that need an application or cannot be downloaded**: the full CODE and CODE-II cohorts, UK
  Biobank, the Nightingale sets (analysis on the platform's cloud only). Worth an application only
  once a first model exists.
- **CODE-II-open** (15,000 exams): its download place was not confirmed.
- **Images, text, synthetic, fetal, sleep and wearable sets** (Tables 7 to 13 of the list note): not
  needed for a first model on 12-lead signals. Single-lead work would start from the PhysioNet/CinC
  Challenge 2017 set (8,528 recordings in four classes) and Icentia11k.

### Cautions for training

- **Label lists differ between sets.** Rows 1, 2, 4 and 6 each use their own statement list, and row
  3 has six flags. One model over all of them needs a mapping to a common list. The ECGBench package
  ships mapping files for the 2020 and 2021 challenges (file names seen on 2026-12-01; content not
  read).
- **Split by patient and test on another hospital.** Rows 1 to 4 come from Germany, China and
  Brazil; holding one whole set out gives an honest test. Row 6 repeats rows 1 and 2, so do not
  count those recordings twice.
- **Recordings differ.** The resting ECGs of these rows run from 5 s to 198 s (row 13 also has
  24-hour recordings); EchoNext is stored at 250 Hz,
  CODE-15% at 400 Hz as the ECGBench catalogue states, most others at 500 Hz. Resampling and
  cropping rules are needed before sets are mixed.
- **Nothing here was checked on data.** Label quality, missing leads and file formats are unknown
  until files are opened.

## Open questions

1. **Is the use commercial?** Proposed default: plan as if it may become commercial. Then rows 1 to
   6, 9 to 12 and 15 are the base: CC BY and CC0 allow commercial use (licence terms as generally
   known, not re-read today). Non-commercial sets stay out. The PhysioNet restricted and credentialed
   licences (version 1.5.0, read on 2026-12-02 on the licence pages of EchoNext and
   MIMIC-IV-ECG-Ext-ICD) are narrower than non-commercial: "The LICENSEE will use the data for the
   sole purpose of lawful use in scientific research and no other." So the add-on of row 7 and rows
   8 and 14 are for research only. A person reads the terms of ODbL (rows 7 and 13) and of the BDSP
   licence (row 16) before those sets are used. The same question is open for ultrasound in
   point 4 (not decided: commercial use) of [DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) (mission of epic 4, public ultrasound datasets).
2. **Which output comes first?** Proposed default: ECG findings on rows 1 to 4, then acute coronary
   syndrome on row 5, then death on row 3.
3. **Download now?** Proposed default: no download until the user says so. The first would be PTB-XL
   (3.2 GB), into a root chosen under [DEC-063](../../decisions/DEC-063-public-non-patient-datasets-root.md) (public non-patient datasets get their own root).

## Next

- The user answers the three open questions.
- A person registers at PhysioNet and starts credentialing if rows 7, 8 or 14 are wanted; it takes
  the person's own account.
- If this becomes project work, it needs a mission record of its own (a new research epic), made in
  a consult session.
