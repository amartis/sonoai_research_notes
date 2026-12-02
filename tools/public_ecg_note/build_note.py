"""Build the journal note on public ECG datasets (journal/2026/2026-12-01-public-ecg-datasets-claude.md).

Kept at the user's request (2026-12-02). It fills the PhysioNet tables of `note_template.md`
(same folder) and counts the rows. PhysioNet rows (title, version, year, access class, licence,
size, DOI) come from PhysioNet's public project list; the content phrase of each row (dict `C`)
was hand-written from the abstract in that list as fetched on 2026-12-01. The tables on other
hosts are hand-written in the template.

The project list is not kept here (1.4 MB of public metadata). Fetch it again with (read-only):

    curl -sS -L -o published.json https://physionet.org/api/v1/project/published/

Usage (standard library only; run from any folder):

    python3 -I build_note.py <published.json> <note_template.md> <out.md>

A newer project list changes versions, years and sizes in the output, and a project that was
renamed or removed makes the script stop with a KeyError on its slug. After writing the output
into `journal/`, run `python tools/build_index.py` so that the DEC IDs in it become links.
"""
import json
import re
import sys

LIC = {
    "Open Data Commons Attribution License v1.0": "ODC-By 1.0",
    "Open Data Commons Open Database License v1.0": "ODbL 1.0",
    "Open Data Commons Public Domain Dedication and License v1.0": "PDDL 1.0",
    "Creative Commons Attribution 4.0 International Public License": "CC BY 4.0",
    "Creative Commons Attribution-ShareAlike 4.0 International Public License": "CC BY-SA 4.0",
    "Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International Public License": "CC BY-NC-SA 4.0",
    "PhysioNet Credentialed Health Data License 1.5.0": "PhysioNet Credentialed Health Data License 1.5.0",
    "PhysioNet Restricted Health Data License 1.5.0": "PhysioNet Restricted Health Data License 1.5.0",
}

# slug -> (short name or None, content phrase). Counts are as the source states them.
C = {
    # ---- Table 2: 12-lead and other multi-lead clinical ECG
    "ptb-xl": ("PTB-XL", "21,799 12-lead ECGs of 10 s from 18,869 patients; 71 SCP-ECG statements (diagnosis, form, rhythm) by up to two cardiologists; recommended training and test splits"),
    "ptb-xl-plus": ("PTB-XL+", "Add-on to PTB-XL: ECG features, median beats or fiducial points from two commercial and one open-source algorithm; automatic diagnosis statements"),
    "ptbdb": ("PTB Diagnostic ECG Database", "549 records from 290 subjects, 15 leads (12 standard and Frank XYZ); clinical summary per record"),
    "ecg-arrhythmia": ("Chapman-Shaoxing and Ningbo: \"A large scale 12-lead electrocardiogram database for arrhythmia study\"", "12-lead ECGs of 45,152 patients at 500 Hz; rhythm and other cardiovascular labels by experts; Chapman University, Shaoxing People's Hospital, Ningbo First Hospital"),
    "mimic-iv-ecg": ("MIMIC-IV-ECG", "About 800,000 12-lead ECGs of 10 s at 500 Hz from nearly 160,000 patients; can be linked to the MIMIC-IV clinical database; cardiologist report link where one exists"),
    "mimic-iv-ecg-demo": ("MIMIC-IV-ECG Demo", "659 12-lead ECGs from 92 patients; a sample of MIMIC-IV-ECG"),
    "mimic-iv-ecg-ext-icd-labels": ("MIMIC-IV-ECG-Ext-ICD", "Labels only: emergency department and hospital discharge diagnoses linked to the MIMIC-IV-ECG records"),
    "mimic-iv-ext-ecg-glucose": ("MIMIC-IV-Ext-ECG-Glucose", "Derived: 437,671 pairs of a blood glucose result and the nearest 12-lead ECG (within 240 minutes), 131,771 patients; quality tiers per pair"),
    "multimodal-emergency-benchmark": ("MIMIC-IV-Ext-MDS-ED", "Derived from MIMIC-IV: first 1.5 hours after arrival at the emergency department (demographics, vital signs, laboratory results, ECG waveforms); 1,428 ICD-10 codes and 15 labels of deterioration, intensive care admission and death"),
    "symile-mimic": ("Symile-MIMIC", "Derived from MIMIC-IV and MIMIC-CXR: 11,622 admissions, each with an ECG, a chest X-ray and up to 50 laboratory results"),
    "echonext": ("EchoNext", "100,000 12-lead ECGs at 250 Hz with a yes-or-no label of structural heart disease from echocardiography; Columbia University Irving Medical Center"),
    "kurias-ecg": ("KURIAS-ECG", "20,000 12-lead records, 2,000 for each of 10 Minnesota code categories; 147 ECG diagnoses coded in SNOMED CT and OMOP-CDM"),
    "challenge-2020": ("PhysioNet/CinC Challenge 2020 (classification of 12-lead ECGs)", "Training sets from several sources: CPSC 2018 (6,877 recordings), an unused CPSC 2018 set (3,453), St Petersburg INCART, PTB, PTB-XL (21,837) and the Georgia 12-lead ECG Challenge Database (10,344 ECGs of 10 s at 500 Hz)"),
    "challenge-2021": ("PhysioNet/CinC Challenge 2021 (two-lead to twelve-lead ECGs)", "The Challenge 2020 sources plus the Chapman-Shaoxing and Ningbo source (45,152 ECGs)"),
    "incartdb": ("St Petersburg INCART 12-lead Arrhythmia Database", "75 annotated 30-minute recordings cut from 32 Holter records; 12 leads at 257 Hz; beat annotations"),
    "ludb": ("Lobachevsky University Electrocardiography Database (LUDB)", "200 12-lead records of 10 s with boundaries and peaks of P waves, QRS complexes and T waves marked by cardiologists"),
    "brugada-huca": ("Brugada-HUCA", "363 12-lead recordings of 12 s at 100 Hz: 162 subjects with a Brugada syndrome diagnosis, 201 without; Hospital Universitario Central de Asturias, Spain"),
    "leipzig-heart-center-ecg": ("Leipzig Heart Center ECG-Database", "Children and adults with congenital heart defects: 12-lead and intracardiac recordings, 1,075.85 minutes, 113,924 annotated beats"),
    "norwegian-athlete-ecg": ("Norwegian Endurance Athlete ECG Database", "28 elite athletes, 10-s resting 12-lead ECGs; read by the machine algorithm and by one cardiologist"),
    "staffiii": ("STAFF III Database", "ECGs of 104 patients having a prolonged balloon inflation in a coronary artery (1995 to 1996)"),
    "wctecgdb": ("Wilson Central Terminal ECG Database", "540 ten-second segments from 92 patients; limb potentials, Wilson central terminal and unipolar chest leads recorded against the right leg"),
    "twadb": ("T-Wave Alternans Challenge Database", "100 multichannel records at 500 Hz: patients at risk of sudden cardiac death, healthy controls and synthetic cases with known T-wave alternans"),
    "mhd-effect-ecg-mri": ("MHD effect on 12-lead and 3-lead ECGs in MRI scanners", "12-lead and 3-lead ECGs recorded inside MRI scanners of 1 T to 7 T; manually annotated"),
    "ecgrdvq": ("ECGRDVQ (ranolazine, dofetilide, verapamil, quinidine)", "Multi-channel ECGs of 22 healthy subjects in a 5-period crossover trial of four QT-prolonging drugs against placebo"),
    "ecgdmmld": ("ECGDMMLD (dofetilide, moxifloxacin, mexiletine, lidocaine, diltiazem)", "ECGs of 22 healthy subjects in a 5-period crossover drug trial"),
    "ecgcipa": ("CiPA ECG Validation Study", "Multi-channel ECGs of 60 subjects given ranolazine, verapamil, lopinavir with ritonavir, chloroquine, dofetilide or diltiazem"),
    "challenge-2011": ("PhysioNet/CinC Challenge 2011 (quality of ECGs collected with mobile phones)", "Data for judging whether an ECG recorded with a mobile phone is of diagnostic quality (content not read)"),
    # ---- Table 4: ambulatory, Holter and arrhythmia
    "mitdb": ("MIT-BIH Arrhythmia Database", "48 two-channel recordings of about 30 minutes from 47 subjects at 360 Hz; about 110,000 expert-reviewed beat annotations"),
    "pwave": ("MIT-BIH Arrhythmia Database P-Wave Annotations", "Manually reviewed P-wave annotations for 12 recordings of the MIT-BIH Arrhythmia Database"),
    "svdb": ("MIT-BIH Supraventricular Arrhythmia Database", "78 half-hour recordings with supraventricular arrhythmias"),
    "vfdb": ("MIT-BIH Malignant Ventricular Ectopy Database", "22 half-hour recordings with sustained ventricular tachycardia, flutter or fibrillation"),
    "cudb": ("CU Ventricular Tachyarrhythmia Database", "35 eight-minute recordings with sustained ventricular tachycardia, flutter or fibrillation"),
    "nsrdb": ("MIT-BIH Normal Sinus Rhythm Database", "18 long-term recordings of subjects with no significant arrhythmia"),
    "excluded": ("Recordings excluded from the NSR DB", "Recordings left out of the MIT-BIH Normal Sinus Rhythm Database because of low-grade arrhythmias"),
    "ltdb": ("MIT-BIH Long-Term ECG Database", "7 recordings of 14 to 22 hours with manually reviewed beat annotations"),
    "afdb": ("MIT-BIH Atrial Fibrillation Database", "25 long-term recordings of subjects with atrial fibrillation, mostly paroxysmal"),
    "ltafdb": ("Long Term AF Database", "84 two-lead recordings at 128 Hz, typically 24 to 25 hours, of subjects with paroxysmal or sustained atrial fibrillation"),
    "afpdb": ("PAF Prediction Challenge Database", "Two-channel recordings made for the 2001 challenge on predicting paroxysmal atrial fibrillation"),
    "aftdb": ("AF Termination Challenge Database", "Two-channel recordings made for the 2004 challenge on spontaneous termination of atrial fibrillation"),
    "edb": ("European ST-T Database", "90 annotated excerpts of ambulatory recordings from 79 subjects; ST and T-wave changes"),
    "ltstdb": ("Long Term ST Database", "86 long recordings of 80 subjects with ischaemic and non-ischaemic ST episodes"),
    "stdb": ("MIT-BIH ST Change Database", "28 recordings, most from exercise stress tests, with ST depression or elevation"),
    "sddb": ("Sudden Cardiac Death Holter Database", "23 complete Holter recordings of patients with a sustained ventricular tachyarrhythmia, most with cardiac arrest"),
    "chfdb": ("BIDMC Congestive Heart Failure Database", "Long-term recordings of 15 subjects with severe congestive heart failure"),
    "nstdb": ("MIT-BIH Noise Stress Test Database", "12 half-hour ECG recordings and 3 half-hour recordings of typical ambulatory noise"),
    "cdb": ("MIT-BIH ECG Compression Test Database", "168 short recordings of 20.48 s chosen to be hard for compression methods"),
    "qtdb": ("QT Database", "Over 100 fifteen-minute two-lead recordings with onset, peak and end marks of P, QRS, T and U waves for 30 to 50 beats each"),
    "but-pdb": ("BUT PDB (P-wave annotations)", "50 two-lead records of 2 minutes taken from three other databases, with P-wave peaks marked by two experts"),
    "butqdb": ("BUT QDB (ECG quality)", "18 long-term single-lead recordings with accelerometer data from 15 subjects in free living; signal quality annotations"),
    "icentia11k-continuous-ecg": ("Icentia11k", "Continuous single-lead ECG at 250 Hz for up to 2 weeks from 11 thousand patients; 2 billion beats labelled for beat type and rhythm"),
    "shdb-af": ("SHDB-AF (Saitama Heart Database Atrial Fibrillation)", "128 Holter recordings from 122 subjects with paroxysmal atrial fibrillation, Japan; 98 recordings have beat-level rhythm annotations"),
    "cpsc2021": ("CPSC 2021 (4th China Physiological Signal Challenge)", "Dynamic (ambulatory) ECG records with the onset and end of atrial fibrillation episodes marked"),
    "challenge-2017": ("PhysioNet/CinC Challenge 2017 (AF from a short single-lead ECG)", "Training set of 8,528 single-lead recordings of 9 s to about 60 s; four classes: normal, atrial fibrillation, other rhythm, too noisy"),
    "noise-holter-database": ("Noise Holter Database", "258 two-lead Holter recordings from distinct subjects with several arrhythmias and real ambulatory noise"),
    "music-sudden-cardiac-death": ("MUSIC (Sudden Cardiac Death in Chronic Heart Failure)", "992 patients with chronic heart failure: a resting ECG, a 24-hour Holter recording and outcomes (sudden cardiac death, pump failure death) over a median of 44 months"),
    "shareedb": ("SHAREE (Smart Health for Assessing the Risk of Events via ECG)", "24-hour Holter recordings of 139 patients with hypertension"),
    "ecg-fragment-high-risk-label": ("ECG Fragment Database for the Exploration of Dangerous Arrhythmia", "Derived: 2-second fragments from the MIT-BIH Malignant Ventricular Ectopy Database grouped by threat to life"),
    "vitaldb-arrhythmia": ("VitalDB Arrhythmia Database", "734,528 s of ECG during surgery from 482 patients; over 660,000 beats labelled in four beat types and 10 rhythm classes, checked by anaesthesiologists"),
    "ahadb": ("AHA Database Sample Excluded Record", "Two signals derived from one recording that was left out of the AHA Database; not the AHA Database itself"),
    "aami-ec13": ("ANSI/AAMI EC13 Test Waveforms", "Synthetic and real waveforms for testing ECG monitors"),
    "ecgiddb": ("ECG-ID Database", "310 lead I recordings of 20 s at 500 Hz from 90 persons"),
    # ---- Table 6: intensive care, operating room, emergency department
    "mimic3wdb": ("MIMIC-III Waveform Database", "67,830 record sets of about 30,000 intensive care patients; bedside monitor waveforms (typically ECG, arterial pressure, respiration, PPG) and numerics"),
    "mimic3wdb-matched": ("MIMIC-III Waveform Database Matched Subset", "22,317 waveform records of 10,282 intensive care patients that can be linked to the MIMIC-III clinical records"),
    "mimic4wdb": ("MIMIC-IV Waveform Database", "First release: 200 records from 198 intensive care patients; ECG, PPG, respiration and blood pressure waveforms"),
    "mimicdb": ("MIMIC Database (the first MIMIC)", "Bedside monitor recordings of intensive care patients; ECG recorded at 500 Hz"),
    "mghdb": ("MGH/MF Waveform Database", "Recordings of 250 patients in critical care units, operating rooms and catheterisation laboratories; ECG and haemodynamic waveforms, 12 to 86 minutes each"),
    "vitaldb": ("VitalDB", "6,388 surgical cases with 486,451 waveform and numeric tracks from operating room monitors, with clinical and laboratory parameters"),
    "barcelona-sicu-signals": ("Barcelona surgical intensive care signals", "4,349 recordings, about 20,500 hours, from bedside monitors over twelve months; ECG at up to 500 Hz"),
    "mc-med": ("MC-MED (Multimodal Clinical Monitoring in the Emergency Department)", "118,385 adult emergency department visits (2020 to 2022): monitored vital signs, ECG, PPG and respiration waveforms, orders, results and outcomes"),
    "alott": ("ALOTT (Alarms, Outcomes Telemetry with Timing)", "Telemetry waveforms (ECG, oxygen saturation) at 60 to 240 Hz from 270 beds and over 15,000 admissions, linked to hospital record data"),
    "vtac": ("VTaC (ventricular tachycardia alarms)", "Over 5,000 monitor alarms for ventricular tachycardia labelled true or false by at least two annotators; over 17,000 waveform recordings with at least two ECG leads"),
    "challenge-2015": ("PhysioNet/CinC Challenge 2015 (false arrhythmia alarms in the ICU)", "Data for reducing false arrhythmia alarms in the intensive care unit (content not read)"),
    "challenge-2014": ("PhysioNet/CinC Challenge 2014 (heart beats in multimodal data)", "Long-term bedside monitor data with ECG and other signals, for locating heart beats"),
    "challenge-2010": ("PhysioNet/CinC Challenge 2010 (Mind the Gap)", "Multiparameter recordings (ECG, blood pressure, respiration) with gaps to fill"),
    "challenge-2009": ("PhysioNet/CinC Challenge 2009 (acute hypotensive episodes)", "Intensive care records from MIMIC II; ECG and arterial pressure at 125 Hz"),
    "kingston-icu-af": ("Kingston ICU AF Dataset", "596 labelled 10-s ECGs from intensive care monitors: 99 atrial fibrillation or flutter, 497 sinus rhythm"),
    "charisdb": ("CHARIS database", "ECG, arterial pressure and intracranial pressure of patients with traumatic brain injury"),
    "i-care": ("I-CARE (International Cardiac Arrest Research consortium)", "Continuous EEG and ECG of comatose patients after cardiac arrest from seven hospitals, with outcome"),
    "picsdb": ("Preterm Infant Cardio-Respiratory Signals Database", "ECG and respiration of ten preterm infants in a neonatal intensive care unit"),
    "bidmc": ("BIDMC PPG and Respiration Dataset", "ECG, PPG and respiration signals taken from the MIMIC II matched waveform database, with manual breath annotations"),
    # ---- Table 7: wearable, multimodal, exercise, stress
    "cebsdb": ("CEBS (ECG, breathing and seismocardiograms)", "ECG, breathing and seismocardiogram of 20 healthy volunteers"),
    "ephnogram": ("EPHNOGRAM", "ECG and heart sound recorded together in 24 healthy adults during 30-minute stress tests"),
    "wrist": ("Wrist PPG During Exercise", "Wrist PPG with motion sensors during walking, running and cycling; chest ECG as reference"),
    "pulse-transit-time-ppg": ("Pulse Transit Time PPG Dataset", "66 records from 22 healthy subjects in 3 activities: PPG at several body sites, motion sensors and annotated ECG"),
    "butppg": ("BUT PPG", "3,888 smartphone PPG recordings of 10 s with ECG for the reference heart rate"),
    "but-cgm": ("BUT CGM", "60 healthy active people for about 10 days in free living: glucose monitor, single-lead ECG, accelerometer, food log, exercise test"),
    "drivedb": ("Stress Recognition in Automobile Drivers", "ECG, muscle activity, skin conductance and respiration of healthy volunteers driving a set route; 18 records"),
    "ecg-spider-clip": ("ECG, skin conductance and respiration from spider-fearful individuals", "57 subjects watching spider video clips; raw ECG, skin conductance and respiration at 100 Hz"),
    "scientisst-move-biosignals": ("ScientISST MOVE", "17 healthy volunteers in everyday activities; ECG, PPG, skin conductance and muscle activity from three wearable devices"),
    "simultaneous-measurements": ("Simultaneous physiological measurements with five devices", "13 healthy adults measured with five devices at once at rest, walking and in a cognitive test"),
    "wearable-exercise-frailty": ("Wearable signals during exercise in frailty", "Single-lead ECG and acceleration of 80 elderly frail patients in exercise tests after open-heart surgery"),
    "senssmarttech": ("SensSmartTech", "338 recordings of 30 s from 32 healthy volunteers: 4 ECG channels, heart sound, PPG and accelerometer"),
    "scg-rhc-wearable-database": ("SCG-RHC", "73 patients: chest-patch ECG and seismocardiogram recorded during right heart catheterisation"),
    "auricle": ("Auricle", "70 participants, 28 with heart failure: ECG, PPG at two sites, seismocardiogram, stethoscope and in-ear audio, blood pressure"),
    "heartcycle": ("HeartCycle", "17 healthy volunteers: impedance cardiography with echocardiography, PPG, heart sounds and ECG"),
    "finger-pip-database": ("Finger - PIP Database", "ECG, PPG and two pressure sensors on the finger at 10 kHz in healthy adults"),
    "cardiowave-portable": ("CardioWave-Portable", "3,849 records of 24 s from 977 adults: single-lead ECG and PPG from a card-type device with cuff blood pressure"),
    "ecg-capable-smartwatches": ("ECG-capable smartwatches", "900 records: four smartwatch models and a reference electrocardiograph recording signals from a patient simulator"),
    "qol-stress": ("QoL_Stress", "66 healthy adults: 132 single-lead ECG scans of 30 s at 250 Hz from a wrist device, skin conductance, stress questionnaires"),
    "tollet": ("tOLIet", "149 recordings from 86 individuals: single-lead ECG from the thighs through a toilet seat, with a 12-lead reference"),
    "macecgdb": ("Motion Artifact Contaminated ECG Database", "Short ECGs of one healthy man during physical activities"),
    "fantasia": ("Fantasia Database", "20 young and 20 elderly healthy subjects, 120 minutes of ECG and respiration at rest"),
    "autonomic-aging-cardiovascular": ("Autonomic Aging", "Resting ECG and continuous blood pressure of 1,121 healthy volunteers (the short description says 1,104)"),
    "prcp": ("Physiologic Response to Changes in Posture", "Ten healthy subjects during tilt and standing up"),
    "cves": ("Cerebral Vasoregulation in Elderly with Stroke", "60 subjects after stroke and 60 controls: ECG and other waveforms during tasks and 24-hour ECG"),
    "multimodal-nback-music": ("Working memory in presence of music", "11 participants in a memory task: ECG with skin conductance, respiration, PPG and other signals"),
    "respiratory-heartrate-dataset": ("Respiratory and heart rate monitoring (aeration study)", "20 subjects: respiratory pressure and flow with ECG and heart-rate belt"),
    # ---- Table 8: sleep
    "apnea-ecg": ("Apnea-ECG Database", "70 single ECG records of about 7 to 10 hours (35 learning, 35 test) with apnoea annotations by human experts"),
    "slpdb": ("MIT-BIH Polysomnographic Database", "Sleep recordings of 18 subjects with ECG, EEG, respiration and other signals"),
    "ucddb": ("St. Vincent's University Hospital / UCD Sleep Apnea Database", "25 full overnight sleep studies with a simultaneous three-channel Holter ECG"),
    "capslpdb": ("CAP Sleep Database", "108 sleep studies; ECG among the channels"),
    "hmc-sleep-staging": ("Haaglanden Medisch Centrum sleep staging database", "151 whole-night sleep studies with EEG, eye, chin muscle and ECG channels"),
    "nch-sleep": ("NCH Sleep DataBank", "3,984 sleep studies of 3,673 children (2017 to 2019) with clinical record data"),
    "psg-ipa": ("PSG-IPA", "20 sleep studies scored by 12 technologists; ECG among the channels"),
    "shhpsgdb": ("Sleep Heart Health Study PSG Database", "Sleep studies from the Sleep Heart Health Study; ECG among the signals"),
    "challenge-2018": ("PhysioNet/CinC Challenge 2018 (You Snooze You Win)", "Sleep studies with EEG, ECG and other signals; arousal annotations"),
    "cps-dataset-sleep": ("Comprehensive Polysomnography (CPS) Dataset", "Sleep studies with ECG among the channels"),
    # ---- Table 9: fetal and animal
    "adfecgdb": ("Abdominal and Direct Fetal ECG Database", "5 women in labour: four abdominal signals and a reference direct fetal ECG"),
    "nifecgdb": ("Non-Invasive Fetal ECG Database", "55 multichannel abdominal recordings of one subject from week 21 to 40 of pregnancy"),
    "nifeadb": ("Non-Invasive Fetal ECG Arrhythmia Database", "12 recordings with fetal arrhythmia and 14 with normal rhythm"),
    "ninfea": ("NInFEA", "60 entries from 39 pregnant women (weeks 21 to 27): 27 electrophysiological channels at 2,048 Hz, fetal Doppler and maternal respiration"),
    "ob1db": ("OB-1 Fetal ECG Database", "Fetal scalp electrograms and uterine activity with beat annotations"),
    "fecgsyndb": ("Fetal ECG Synthetic Database", "Simulated adult and non-invasive fetal ECG signals"),
    "challenge-2013": ("PhysioNet/CinC Challenge 2013 (noninvasive fetal ECG)", "Non-invasive fetal ECG signals for locating fetal QRS complexes and estimating the QT interval"),
    "physiozoo": ("PhysioZoo", "Animal ECG (dogs, rabbits, mice) with corrected R-peak and quality annotations"),
    "cardiac-accel-canine-porcine": ("Epicardial accelerometer data from canines and porcines", "Animal data: 289 recordings from 19 dogs and 27 pigs; heart-wall acceleration with ECG and ventricular pressure"),
    "veterinary-vitals-anesthesia": ("Veterinary vital signs during general anaesthesia", "Animal data: arterial pressure and lead II ECG waveforms at 500 Hz during anaesthesia"),
    # ---- Table 10: electrophysiology and interval-only sets
    "iafdb": ("Intracardiac Atrial Fibrillation Database", "Recordings inside the right atrium of 8 patients in atrial fibrillation or flutter, with 3 surface ECG leads"),
    "argo": ("ARGO", "9 patients with ventricular tachycardia after infarction: 1,962 entries of electrograms from inside the heart, 12-lead ECGs and mapping data, annotated by three experts"),
    "challenge-2007": ("PhysioNet/CinC Challenge 2007 (ECG imaging of myocardial infarction)", "Body-surface ECG data with torso geometry, compared against MRI"),
    "crisdb": ("CAST RR Interval Sub-Study Database", "Intervals between beats only, from Holter recordings of the Cardiac Arrhythmia Suppression Trial"),
    "chf2db": ("Congestive Heart Failure RR Interval Database", "Beat annotations only, for 29 long-term recordings; no ECG waveform"),
    "nsr2db": ("Normal Sinus Rhythm RR Interval Database", "Beat annotations only, for 54 long-term recordings; no ECG waveform"),
    "mvtdb": ("Spontaneous Ventricular Tachyarrhythmia Database", "135 pairs of beat-interval series from implanted defibrillators in 78 subjects"),
    "szdb": ("Post-Ictal Heart Rate Oscillations in Partial Epilepsy", "Heart rate after seizures in patients with partial epilepsy"),
    "chaos-heart-rate": ("Is the normal heart rate chaotic?", "15 beat-interval series of about 24 hours in health and disease"),
    "rr-interval-healthy-subjects": ("RR interval time series from healthy subjects", "Beat intervals from Holter recordings of healthy subjects; no ECG waveform"),
    "actes-cycloergometer-exercise": ("Graded cycloergometer exercise testing", "Beat intervals derived from a 12-lead ECG during exercise tests, with respiratory measures"),
    # ---- Table 11 (text) rows that live on PhysioNet
    "mimic-iv-ext-cardiac-disease": ("MIMIC-IV-Ext Cardiac Disease", "Derived from MIMIC-IV; includes the machine-written ECG reports as text"),
}

GROUPS = {
    "PN_12LEAD": ["ptb-xl", "ptb-xl-plus", "ptbdb", "ecg-arrhythmia", "mimic-iv-ecg", "mimic-iv-ecg-demo",
                  "mimic-iv-ecg-ext-icd-labels", "mimic-iv-ext-ecg-glucose", "multimodal-emergency-benchmark",
                  "symile-mimic", "echonext", "kurias-ecg", "challenge-2020", "challenge-2021", "incartdb", "ludb",
                  "brugada-huca", "leipzig-heart-center-ecg", "norwegian-athlete-ecg", "staffiii", "wctecgdb",
                  "twadb", "mhd-effect-ecg-mri", "ecgrdvq", "ecgdmmld", "ecgcipa"],
    "PN_AMB": ["mitdb", "pwave", "svdb", "vfdb", "cudb", "nsrdb", "excluded", "ltdb", "afdb", "ltafdb", "afpdb",
               "aftdb", "edb", "ltstdb", "stdb", "sddb", "chfdb", "nstdb", "cdb", "qtdb", "but-pdb", "butqdb",
               "icentia11k-continuous-ecg", "shdb-af", "cpsc2021", "challenge-2017", "noise-holter-database",
               "music-sudden-cardiac-death", "shareedb", "ecg-fragment-high-risk-label", "vitaldb-arrhythmia",
               "ahadb", "aami-ec13", "ecgiddb", "challenge-2011"],
    "PN_ICU": ["mimic3wdb", "mimic3wdb-matched", "mimic4wdb", "mimicdb", "mghdb", "vitaldb", "barcelona-sicu-signals",
               "mc-med", "alott", "vtac", "challenge-2015", "challenge-2014", "challenge-2010", "challenge-2009",
               "kingston-icu-af", "charisdb", "i-care", "picsdb", "bidmc"],
    "PN_WEAR": ["cebsdb", "ephnogram", "wrist", "pulse-transit-time-ppg", "butppg", "but-cgm", "drivedb",
                "ecg-spider-clip", "scientisst-move-biosignals", "simultaneous-measurements",
                "wearable-exercise-frailty", "senssmarttech", "scg-rhc-wearable-database", "auricle", "heartcycle",
                "finger-pip-database", "cardiowave-portable", "ecg-capable-smartwatches", "qol-stress", "tollet",
                "macecgdb", "fantasia", "autonomic-aging-cardiovascular", "prcp", "cves", "multimodal-nback-music",
                "respiratory-heartrate-dataset"],
    "PN_SLEEP": ["apnea-ecg", "slpdb", "ucddb", "capslpdb", "hmc-sleep-staging", "nch-sleep", "psg-ipa", "shhpsgdb",
                 "challenge-2018", "cps-dataset-sleep"],
    "PN_FETAL": ["adfecgdb", "nifecgdb", "nifeadb", "ninfea", "ob1db", "fecgsyndb", "challenge-2013", "physiozoo",
                 "cardiac-accel-canine-porcine", "veterinary-vitals-anesthesia"],
    "PN_EP": ["iafdb", "argo", "challenge-2007", "crisdb", "chf2db", "nsr2db", "mvtdb", "szdb", "chaos-heart-rate",
              "rr-interval-healthy-subjects", "actes-cycloergometer-exercise"],
}

# Compact list: the abstract mentions ECG, but ECG is a side signal or not a waveform set.
OTHER = ["eye-tracking-ecg", "mimic-iii-ext-ppg", "siena-scalp-eeg", "cded", "cerebral-vasoreg-diabetes",
         "propofol-anesthesia-dynamics", "multimodal-surgery-anesthesia", "virtual-reality-piloting", "target-map",
         "openox-repo", "bigideaslab-step-hr-smartwatch", "kiel-cardio", "challenge-2016",
         "mimic-iv-ext-cardiac-disease"]


def size(n):
    n = n or 0
    if n >= 1e12:
        return f"{n / 1e12:.1f} TB"
    if n >= 1e9:
        return f"{n / 1e9:.1f} GB"
    return f"{max(1, round(n / 1e6))} MB"


def access(p):
    lic = (p.get("license") or {}).get("name") or "licence not listed"
    return f"{p['access_policy']}; {LIC.get(lic, lic)}"


def row(p, name, content):
    doi = p.get("core_doi") or p.get("version_doi")
    doi_cell = f"[{doi}](https://doi.org/{doi})" if doi else "none listed"
    return (f"| [{name}](https://physionet.org/content/{p['slug']}/) | {content} | "
            f"{p['version']}, {p['publish_date'][:4]} | {access(p)} | {size(p.get('main_storage_size'))} | {doi_cell} |")


def main():
    published, template, out = sys.argv[1:4]
    projects = {p["slug"]: p for p in json.load(open(published)) if p.get("is_latest_version")}
    text = open(template, encoding="utf-8").read()
    head = ("| Dataset | Content, as the source states it | Version, year | Access class; licence | Size | Data DOI |\n"
            "|---|---|---|---|---|---|")
    counts = {}
    for key, slugs in GROUPS.items():
        rows = []
        for s in slugs:
            name, content = C[s]
            rows.append(row(projects[s], name or projects[s]["title"], content))
        counts[key] = len(rows)
        text = text.replace("{{" + key + "}}", head + "\n" + "\n".join(rows))
        text = text.replace("{{" + key + "_ROWS}}", "\n".join(rows))
    other = []
    for s in OTHER:
        p = projects[s]
        other.append(f"[{p['title']}](https://physionet.org/content/{s}/) ({access(p)})")
    counts["PN_OTHER"] = len(other)
    text = text.replace("{{PN_OTHER}}", "; ".join(other))
    used = set(OTHER) | {s for v in GROUPS.values() for s in v}
    assert len(used) == sum(len(v) for v in GROUPS.values()) + len(OTHER), "a slug is listed twice"
    counts["PN_ALL"] = len(used)
    for k, v in counts.items():
        text = text.replace("{{N_" + k + "}}", str(v))
    left = re.findall(r"\{\{[A-Z0-9_]+\}\}", text)
    assert not left, f"unfilled placeholders: {left}"
    # count table rows per "**Table N." block for the summary check
    n_rows = {}
    cur = None
    for line in text.splitlines():
        m = re.match(r"\*\*Table (\d+)\.", line)
        if m:
            cur = int(m.group(1)); n_rows[cur] = 0; continue
        if cur and line.startswith("|") and not line.startswith("|---") and not line.startswith("| Dataset |") \
                and not line.startswith("| Hub |") and not line.startswith("| Source |"):
            n_rows[cur] += 1
        elif cur and not line.startswith("|") and n_rows.get(cur, 0) > 0:
            cur = None
    total = sum(v for k, v in n_rows.items() if k >= 2)
    pn_rows = sum(len(v) for v in GROUPS.values())
    text = text.replace("@@TOTAL@@", str(total)).replace("@@PNROWS@@", str(pn_rows))
    assert "@@" not in text
    open(out, "w", encoding="utf-8").write(text)
    print("rows per table:", n_rows, "| total (tables 2+):", total, "| PhysioNet rows:", pn_rows)
    print("PhysioNet counts:", counts)


if __name__ == "__main__":
    main()
