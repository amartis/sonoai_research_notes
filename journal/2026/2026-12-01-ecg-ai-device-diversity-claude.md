# 2026-12-01

ECG AI: how device diversity (number of leads, Holter or not, sampling rate) shapes model
design and training, and which papers diagnose or predict from ECG. Written by Claude
(Fable 5.2) at the user's request. General study: ECG is outside this project (ultrasound),
so the note is not tied to any project dataset, task, epic or record, and it is not a decision.

## Done

- Ran about 60 web searches on 2026-12-01 and wrote down what they returned: the effect of
  device diversity (section 1), 32 papers that diagnose or predict from ECG (section 2),
  the models and preprocessing they use (section 3), my reading of it (section 4).
- No agent was started (one session, searches only). Nothing was downloaded. No project
  data was read.

**How each fact was checked.** I did not open any paper's full text. The "Check" column says
where the numbers come from:

- **abstract**: the search returned the abstract or the publisher, PubMed, PMC or arXiv text
  with these numbers.
- **secondary**: the numbers come from a press release, a project page or another paper's
  summary, not from the paper itself.
- **memory**: I did not check it today. Treat it as unverified.

Links are the ones the searches returned; I did not open them.

Abbreviations: ECG, electrocardiogram; AF, atrial fibrillation; EF, left-ventricular ejection
fraction (share of blood the left ventricle pumps out per beat); LVSD, left-ventricular
systolic dysfunction (low EF); HCM, hypertrophic cardiomyopathy; AS, aortic stenosis; OMI,
occlusion myocardial infarction; VT, ventricular tachycardia; AUC, area under the receiver
operating characteristic curve; F1, harmonic mean of precision and sensitivity; HR, hazard
ratio; CI, confidence interval; CNN, convolutional neural network; ResNet, residual CNN; ViT,
vision transformer; SSL, self-supervised learning; MAE, masked autoencoder; CinC, the yearly
PhysioNet / Computing in Cardiology Challenge; SNR, signal-to-noise ratio; RCT, randomised
controlled trial.

## Observations

### 1. How device diversity affects model design and training

**Table 1. What the devices and public datasets actually record. Sorted from hospital
12-lead to wearable single-lead. Counts are as the source states them.**

| Source | Leads | Length | Sampling rate | Notes | Check |
|---|---|---|---|---|---|
| [PTB-XL](https://arxiv.org/abs/2004.13701) (hospital, Germany) | 12 | 10 s | 500 Hz, also used at 100 Hz | 21,799 records, 18,869 patients (another source: 21,837 and 18,885) | abstract |
| [MIMIC-IV-ECG](https://www.physionet.org/content/mimic-iv-ecg/1.0/) (hospital, USA) | 12 | 10 s | 500 Hz | about 800,000 ECGs, nearly 160,000 patients | abstract |
| CODE-15% (telehealth, Brazil; part of the CODE data of [Ribeiro 2020](https://doi.org/10.1038/s41467-020-15432-4)) | 12 | 7 to 10 s | 400 Hz | 345,779 exams, 233,770 patients | abstract |
| Wearable 12-lead of [Lai 2023](https://www.nature.com/articles/s41467-023-39472-8) | 12 (10 electrodes, Mason-Likar placement on the torso) | 15 s | 500 Hz | 658,486 ECGs, 164,538 labelled | abstract |
| [CinC 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5978770) (AliveCor handheld) | 1 (lead I, hand to hand) | 9 to 61 s | 300 Hz | band-pass 0.5 to 40 Hz applied inside the device; 8,528 training recordings | abstract |
| [Smartwatch test set on PhysioNet](https://www.physionet.org/content/ecg-capable-smartwatches/) | 1 (lead I) | 30 s | Apple Watch Series 9: 512 Hz; Samsung Galaxy Watch 6: 500 Hz; Withings ScanWatch: 300 Hz; Fitbit Sense 2: 250 Hz | a research dataset, not the vendors' specification | abstract |
| [Icentia11k](https://physionet.org/content/icentia11k-continuous-ecg/) (CardioSTAT patch) | 1 (modified lead I) | up to 2 weeks, continuous | 250 Hz, 16 bit | 11,000 patients, about 2.8 billion labelled beats | abstract |
| Patch data of [Hannun 2019](https://doi.org/10.1038/s41591-018-0268-3) (iRhythm) | 1 | ambulatory records | 200 Hz | the 200 Hz is stated in the group's 2017 preprint ([arXiv 1707.01836](https://arxiv.org/abs/1707.01836)), not seen in the 2019 text | abstract (rate: preprint) |
| Ambulatory recordings of [Johnson 2025](https://doi.org/10.1038/s41591-025-03516-x) | not stated in what I saw | mean 14 ± 10 days | not stated in what I saw | 14,606 recordings | abstract |

So one "ECG" can be 12 channels × 10 s at 500 Hz (60,000 numbers) or 1 channel × 14 days at
250 Hz (about 300 million numbers). A model built for one does not fit the other.

**Table 2. Each kind of diversity, what it forces in the model or the training, and the
evidence. Sorted by how much evidence I found.**

| Diversity | What it changes in design and training | Evidence | Check |
|---|---|---|---|
| Number of leads | The input layer and the training recipe. Three known answers: (a) cut the wanted lead out of hospital 12-lead data and train on that; (b) hide leads at random during training so one model accepts any subset; (c) encode each lead with shared weights plus a "which lead" embedding. | (a) [Khunte 2023](https://doi.org/10.1038/s41746-023-00869-w), [Attia 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9805528). (b) Random lead masking, each lead hidden with probability 0.5: [Oh 2022](https://arxiv.org/abs/2203.06889), reused in [ECG-FM](https://arxiv.org/abs/2408.05178); random lead selection: [Self-DANA](https://arxiv.org/abs/2507.14151). (c) [ST-MEM](https://arxiv.org/abs/2402.09450). | abstract |
| Fewer leads: how much is lost | Less than expected for rhythm and for many labels; more for single-lead wearables. Site and database shift costs more than dropping leads. | CinC 2021 ("Will Two Do?", 68 teams, 12, 6, 4, 3 and 2 leads): score differences between lead sets were smaller than between test databases ([Reyna 2022](https://pubmed.ncbi.nlm.nih.gov/35815673/)). Winner ISIBrno-AIMT, hidden validation scores 0.64, 0.62, 0.63, 0.63, 0.62 for 12, 6, 4, 3, 2 leads ([entry paper](https://www.cinc.org/2021/Program/accepted/14.html)); team prna, 0.58, 0.55, 0.55, 0.54, 0.53 ([arXiv 2109.15129](https://arxiv.org/abs/2109.15129)). Low EF: AUC 0.93 on 12 leads ([Attia 2019](https://doi.org/10.1038/s41591-018-0240-2)), 0.885 on Apple Watch lead I ([Attia 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9805528)). 5-year cardiovascular death: 0.83 on 12 leads, 0.80 on lead I only ([Hughes 2023](https://www.nature.com/articles/s41746-023-00916-6)). [ECGFounder](https://arxiv.org/abs/2410.04133) reports a clear gap between single-lead and multi-lead. | abstract |
| Sampling rate | Resample everything to one rate before the model. Kernel sizes and window lengths are counted in samples, so they are tied to the rate. A lower rate makes training cheaper. | PTB-XL benchmark: one model (fcn_wang) reached AUC 0.925 at 100 Hz and 0.919 at 500 Hz, with filter sizes scaled by 5 for 500 Hz ([Strodthoff 2021](https://arxiv.org/abs/2004.13701)). Three datasets: rates down to 50 Hz performed like 500 Hz and cut memory and time ([Salimi 2023](https://arxiv.org/abs/2311.04229)). A review of CinC 2021 entries suspects 64 Hz was too low for one low-ranked team ([Cornely and Mirsky 2022](https://cinc.org/archives/2022/pdf/CinC2022-252.pdf)). For AF, the best rate depended on the architecture ([arXiv 2604.16437](https://arxiv.org/abs/2604.16437), preprint, abstract only). | abstract |
| Recording length (10 s snapshot, 30 s strip, days of Holter or patch) | Short records: one label per record. Long records: labels per beat or per window, a model that scans windows, then a second stage that sums up the patient. Prediction tasks use the first part of a long record as input and the rest as the label. | Ensemble with beat-by-beat labels over 14-day recordings ([Johnson 2025](https://doi.org/10.1038/s41591-025-03516-x)). First 24 h in, AF in the next 15 days out; a CNN on heart-rate plots plus a beat-level model with attention, joined by logistic regression ([Singh 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9708000)). First 24 h in, sustained VT in the rest of 14 days out ([Fiorina 2025](https://doi.org/10.1093/eurheartj/ehaf073)). Tokeniser for seconds to hours, 100 to 1000 Hz, 1 to 12 leads ([AnyECG](https://arxiv.org/abs/2411.17711)). | abstract |
| Noise and device filters (dry electrodes, motion, built-in band-pass) | Train with device-like noise; check on real device recordings, not only on a lead cut from hospital data. | Lead I model for low EF: AUC 0.90 on clean data for both models; with wearable-like noise at SNR 0.5 the standard model fell to 0.72, the noise-trained one kept 0.87 ([Khunte 2023](https://doi.org/10.1038/s41746-023-00869-w)). The same paper notes weaker results on real wearable data than on leads cut from 12-lead ECGs. AliveCor data arrive already band-passed at 0.5 to 40 Hz ([CinC 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5978770)). | abstract |
| Stored format (digital signal, printed paper, photo) | Either a 2-D image model, or a digitiser that turns the picture back into a signal. | Image model (EfficientNet-B3) matched the signal model on 6 rhythm and conduction labels ([Sangha 2022](https://doi.org/10.1038/s41467-022-29153-3)). CinC 2024: best digitiser used a Hough transform plus U-Net segmentation; best image classifier used ConvNeXt, F1 0.817 ([digitiser paper](https://arxiv.org/abs/2410.14185)). | abstract |
| Site, population, vendor | Split by patient and test on an outside site. Expect a drop. | HCM: AUC 0.96 at the home site ([Ko 2020](https://doi.org/10.1016/j.jacc.2019.12.030)), 0.922 in three outside cohorts. Structural heart disease: 85% inside, 78 to 80% outside ([EchoNext project page](https://members.dbmi.columbia.edu/CRADLE/EchoNext.html)). On the MIT-BIH beat data, mixing one patient's beats into training and test inflates results; the inter-patient split of de Chazal 2004 avoids it ([arXiv 2206.14200](https://arxiv.org/abs/2206.14200)). | abstract; EchoNext: secondary |

Two points from memory, not checked today: (1) of the 12 standard leads only 8 are
independent, because leads III, aVR, aVL and aVF are computed from leads I and II; so
"12 leads to 8" loses nothing, while "12 leads to 1" loses the chest leads. A reconstruction
study agrees in part: chest lead V3 was the hardest to rebuild from the limb leads
([Gradowski and Buchner 2025](https://arxiv.org/abs/2502.00559), abstract). (2) Diagnostic
ECG machines keep a wider band (about 0.05 to 150 Hz) than monitors and wearables (about 0.5
to 40 Hz); the narrow band distorts the ST segment. I found the guideline
(Kligfield 2007, Circulation 115:1306) but not its numbers.

**Table 3. Pretrained ("foundation") ECG models and how each one copes with device
diversity. Sorted by pretraining size.**

| Model | Pretraining data | Training signal | Architecture | Rate | Lead handling | Check |
|---|---|---|---|---|---|---|
| [ECGFounder](https://arxiv.org/abs/2410.04133) (NEJM AI 2025) | 10,771,552 ECGs, 150 labels | supervised | RegNet-style CNN | not confirmed | 12-lead, extended to single-lead with lead augmentation | abstract |
| [HuBERT-ECG](https://www.medrxiv.org/content/10.1101/2024.11.14.24317328) | 9.1 million 12-lead ECGs, 4 countries | predict masked parts (HuBERT) | transformer, 30.5 M to 188.6 M parameters | 100 Hz | 12-lead | abstract; rate and sizes: secondary |
| [ECG-FM](https://arxiv.org/abs/2408.05178) (JAMIA Open 2025) | 1.5 million ECGs | wav2vec 2.0 masking, plus contrast between neighbouring segments, plus random lead masking | transformer | 500 Hz, 5 s input | any subset of the 12 leads | abstract |
| [ST-MEM](https://arxiv.org/abs/2402.09450) (ICLR 2024) | 188,480 ECGs | masked autoencoder | 1-D ViT, patches per lead, lead embeddings | not confirmed | reduced-lead settings tested | abstract; size: secondary |
| ECG-JEPA (no link confirmed) | not confirmed | predict hidden parts in embedding space | ViT, 85.4 M parameters | 500 Hz | 12-lead | secondary |
| ECG-CPC (in the [benchmark paper](https://arxiv.org/abs/2509.25095)) | not confirmed | contrastive predictive coding | compact structured state-space model | not confirmed | 12-lead | abstract |
| [MERL](https://proceedings.mlr.press/v235/liu24bg.html) (ICML 2024) | ECGs paired with reports | ECG-to-text contrast | not confirmed | not confirmed | classifies with a text prompt and no labels: mean AUC 75.2% over six datasets | abstract |
| [CLOCS](https://proceedings.mlr.press/v139/kiyasseh21a.html) (ICML 2021) | public sets | contrast across leads, time and patients | CNN | not confirmed | treats other leads of the same record as positives | abstract |

One independent benchmark ([Al-Masud, Lopez Alcaraz and Strodthoff, ICLR 2026](https://arxiv.org/abs/2509.25095),
8 pretrained models, 26 tasks, 12 public datasets) found: only ECGFounder, ECG-JEPA and
ECG-CPC beat a strong supervised baseline on adult ECG interpretation; pretraining cut the
labels needed by 3.3 to 9 times; gaps remain for heart structure, outcome prediction and
patient traits; the small ECG-CPC won 5 of 7 task groups ("architecture matters more than
scale"). Caveat: ECG-CPC is the benchmark authors' own model.

### 2. Papers that diagnose or predict from ECG

"Model" and "Result" are as the abstract states them. A blank model cell would mean I could
not confirm it; I wrote "not confirmed" instead.

**Table 4. Reading what a cardiologist can read (rhythm, conduction, standard statements).
Sorted by year.**

| Paper | Input | Data | Model | Result | Check |
|---|---|---|---|---|---|
| [CinC 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5978770) | 1 lead, 9 to 61 s, 300 Hz | 8,528 training, 3,658 hidden test recordings | many entries | four teams tied at F1 0.83 (normal, AF, other, noisy); a vote of 45 entries reached 0.87 | abstract |
| [Hannun 2019, Nat Med](https://doi.org/10.1038/s41591-018-0268-3) | 1 lead, ambulatory patch | 91,232 records, 53,549 patients (another version: 53,877); test 328 records | deep 1-D CNN, end to end on the raw signal (34 layers in the 2017 preprint) | 12 rhythm classes; mean AUC 0.97; mean F1 0.837 against 0.780 for the average cardiologist | abstract |
| [Ribeiro 2020, Nat Commun](https://doi.org/10.1038/s41467-020-15432-4) | 12 leads, 400 Hz | 2,322,513 ECGs, 1,676,384 patients | 1-D ResNet | 6 abnormalities; F1 above 80%, specificity above 99%; better than cardiology residents | abstract |
| [CinC 2020 winner (prna)](https://moody-challenge.physionet.org/2020/papers/107.pdf) | 12 leads | challenge data only | CNN layers, then a transformer encoder, joined with hand-made features | 1st of 41 ranked teams | abstract |
| [Strodthoff 2021](https://arxiv.org/abs/2004.13701) | 12 leads, 100 Hz | PTB-XL | benchmark of deep time-series classifiers | ResNet-type and Inception-type CNNs were best on all tasks | abstract |
| [CinC 2021 winner (ISIBrno-AIMT)](https://www.cinc.org/2021/Program/accepted/14.html) | 12, 6, 4, 3, 2 leads | challenge data | ResNet with multi-head attention, ensemble | 1st in the 12-, 3- and 2-lead categories | abstract |
| [Lai 2023, Nat Commun](https://www.nature.com/articles/s41467-023-39472-8) | wearable 12 leads, 15 s, 500 Hz | 658,486 ECGs, 164,538 labelled | SSL pretraining, then a classifier | 60 diagnostic terms; held up in a 2-month online test of 12,521 ECGs | abstract (scores not seen) |
| [Johnson 2025, Nat Med](https://doi.org/10.1038/s41591-025-03516-x) | ambulatory, mean 14 days | 14,606 recordings, 167 technicians | ensemble (DeepRhythmAI, a company product) | critical arrhythmias: sensitivity 98.6% (95% CI 97.7 to 99.4) against 80.3% for technicians; missed cases 3.2 against 44.3 per 1,000 patients; false positives 12 against 5 per 1,000 patient-days. Lead author consults for the company. | abstract |

**Table 5. Finding disease a human does not see on the ECG. Sorted by year.**

| Paper | Target (reference test) | Input | Data | Model | Result | Check |
|---|---|---|---|---|---|---|
| [Attia 2019, Nat Med](https://doi.org/10.1038/s41591-018-0240-2) | EF ≤ 35% (echo) | 12 leads | 44,959 patients to train, 52,870 to test | CNN | AUC 0.93, sensitivity 86.3%, specificity 85.7% | abstract |
| [Attia 2019, Lancet](https://doi.org/10.1016/S0140-6736%2819%2931721-0) | AF, from an ECG in normal rhythm | 12 leads | 180,922 patients, 649,931 ECGs | CNN (memory) | AUC 0.87 (95% CI 0.86 to 0.88); 0.90 with all ECGs of the first month | abstract |
| [Ko 2020, JACC](https://doi.org/10.1016/j.jacc.2019.12.030) | HCM | 12 leads | 2,448 HCM, 51,153 controls | CNN | AUC 0.96; 0.922 in a later outside validation | abstract |
| [Cohen-Shelly 2021, Eur Heart J](https://pubmed.ncbi.nlm.nih.gov/?term=Electrocardiogram+screening+for+aortic+valve+stenosis+using+artificial+intelligence) (link is a title search) | moderate or severe AS (echo) | 12 leads | 258,607 patients | CNN | AUC 0.85, sensitivity 78%, specificity 74% | abstract |
| Elias 2022 ("ValveNet"; journal not confirmed, no link) | AS, aortic and mitral regurgitation | 12 leads | 43,165 patients to train, 21,048 to test | CNN | not seen | secondary |
| [Sangha 2022, Nat Commun](https://doi.org/10.1038/s41467-022-29153-3) | 6 rhythm and conduction labels, from pictures | ECG images | 2,228,236 ECGs drawn as images | EfficientNet-B3 (2-D CNN) | image model about equal to signal model | abstract |
| [Attia 2022, Nat Med](https://pmc.ncbi.nlm.nih.gov/articles/PMC9805528) | EF ≤ 40% | Apple Watch lead I | prospective, remote; 16 patients with low EF | 12-lead model retrained for one lead | AUC 0.885 (95% CI 0.823 to 0.946); 13 of 16 found | abstract |
| [Khunte 2023, npj Digit Med](https://doi.org/10.1038/s41746-023-00869-w) | low EF | lead I, with added noise | 385,601 ECG and echo pairs, 116,210 patients | deep model (type not confirmed) trained with noise in four frequency bands | AUC 0.90 clean; 0.87 at SNR 0.5 (standard model: 0.72) | abstract |
| [Sangha 2023, Circulation](https://pubmed.ncbi.nlm.nih.gov/37489538/) | low EF, from pictures | ECG images | not seen | image model (type not confirmed) | AUC 0.91 inside; 0.90 to 0.95 at six outside sites | abstract |
| [Al-Zaiti 2023, Nat Med](https://doi.org/10.1038/s41591-023-02396-3) | OMI at first contact | 12 leads | 7,313 patients, several sites, prospective | machine learning on ECG features (I recall a random forest: memory) | better than clinicians and commercial ECG software | abstract; model type: memory |
| [Herman 2024, Eur Heart J Digit Health](https://doi.org/10.1093/ehjdh/ztad074) | OMI | 12 leads | international | deep model ("Queen of Hearts", a company product) | AUC 0.941 in the preprint, 0.938 on the vendor page | secondary |
| [Poterucha 2025, Nature](https://doi.org/10.1038/s41586-025-09227-0) | any structural heart disease (echo) | 12 leads | more than 1 million ECG and echo pairs | deep learning model ("EchoNext"; type not confirmed), weights released | AUC 85% inside, 78 to 80% at three outside sites; on 3,200 ECGs it found 77% against 64% for cardiologists | secondary |

**Table 6. Predicting what has not happened yet. Sorted by year.**

| Paper | Predicts | Input | Data | Model | Result | Check |
|---|---|---|---|---|---|---|
| [Raghunath 2020, Nat Med](https://www.nature.com/articles/s41591-020-0870-z) | death within 1 year | 12 leads | 1,169,662 ECGs, 253,397 patients | deep network on raw voltage | AUC 0.88; 0.85 on ECGs read as normal (n = 45,285) | abstract |
| [Raghunath 2021, Circulation](https://pmc.ncbi.nlm.nih.gov/articles/PMC7996054) (link not confirmed as this paper) | new AF within 1 year | 12 leads | 1.6 million ECGs, about 430,000 patients | deep network | AUC 0.85, area under the precision-recall curve 0.22; flagged 62% of patients with an AF-related stroke within 3 years | abstract |
| [Lima 2021, Nat Commun](https://doi.org/10.1038/s41467-021-25351-7) | death, through "ECG age" | 12 leads | 1,558,415 patients | deep network that predicts age (same group as Ribeiro 2020) | ECG age more than 8 years above real age: HR 1.79 (95% CI 1.69 to 1.90) | abstract |
| Khurshid 2022 (journal not confirmed; [link not confirmed](https://pmc.ncbi.nlm.nih.gov/articles/PMC8748400)) | AF within 5 years | 12 leads | primary-care cohort | CNN ("ECG-AI") | AUC 0.82, the clinical score CHARGE-AF 0.80, both together 0.84 | secondary |
| [Singh 2022, Eur Heart J Digit Health](https://pmc.ncbi.nlm.nih.gov/articles/PMC9708000) | AF in the next 15 days | first 24 h of a Holter | recordings of 7 to 15 days | CNN on heart-rate plots, beat-level model with attention, logistic regression on top | AUC 79.4% inside, 75.8% outside | abstract |
| [Hughes 2023, npj Digit Med](https://www.nature.com/articles/s41746-023-00916-6) | cardiovascular death within 5 years | 12 leads; also lead I alone | Stanford, two outside sites | CNN ("SEER") | AUC 0.83 (95% CI 0.81 to 0.85); 0.80 with lead I only; 0.78 at one outside site | abstract |
| [Sau 2024, Lancet Digit Health](https://www.medrxiv.org/content/10.1101/2024.01.13.24301267) (link is the preprint) | time to death and to heart events | 12 leads | 1,163,401 ECGs, 189,539 patients; five outside cohorts | deep network with a discrete-time survival output ("AIRE") | concordance index 0.775 for death; 0.638 to 0.773 outside | abstract |
| [Fiorina 2025, Eur Heart J](https://doi.org/10.1093/eurheartj/ehaf073) | sustained VT in the following days | first 24 h, 1 lead | 247,254 recordings of 14 days, six countries | deep network | AUC 0.957 inside, 0.948 outside | abstract |

**Table 7. Trials: does using the model change care? Sorted by year. These are the
strongest evidence in this note.**

| Trial | Design | n | Result | Check |
|---|---|---|---|---|
| [Yao 2021, Nat Med (EAGLE)](https://www.nature.com/articles/s41591-021-01335-4) | cluster RCT in primary care; clinicians saw the low-EF model's result or not | 22,641 adults, 120 care teams | new low-EF diagnoses within 90 days: 2.1% against 1.6%, odds ratio 1.32 (95% CI 1.01 to 1.61) | abstract |
| [Noseworthy 2022, Lancet (BEAGLE)](https://pubmed.ncbi.nlm.nih.gov/36179758/) | prospective, not randomised; the AF model chose who wore a monitor | 1,003 | AF found in 7.6% of the high-risk group and 1.6% of the low-risk group over a mean 22.3 days | abstract |
| [Lin 2024, Nat Med](https://pubmed.ncbi.nlm.nih.gov/38684860/) | RCT in hospital; alert to the physician when the ECG model predicts high risk of death | 15,965 patients, 39 physicians | 90-day death 3.6% against 4.3%; in patients with a high-risk ECG, HR 0.69 (95% CI 0.53 to 0.90) | abstract |
| [Adedinsewo 2024, Nat Med (SPEC-AI Nigeria)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11485252/) | RCT; AI screening with a digital stethoscope and a 12-lead ECG against usual care, pregnant and postpartum women | 1,232 randomised | about twice as many cases of pregnancy-related low EF found (press release wording) | abstract; effect size: secondary |

Review to start from: [Siontis, Noseworthy, Attia, Friedman 2021, Nat Rev Cardiol](https://doi.org/10.1038/s41569-020-00503-2)
(abstract).

### 3. Models and preprocessing used

**Models.** What the papers of Tables 4 to 6 use, most common first:

1. **1-D CNN, often a ResNet, on the raw signal**, leads as input channels. Named as a CNN
   in the abstracts of Hannun 2019, Ribeiro 2020 (ResNet), Attia 2019 (low EF), Ko 2020,
   Cohen-Shelly 2021 and Hughes 2023. Raghunath, Lima, Sau, Fiorina and Poterucha say only
   "deep neural network" or "deep learning" in what I saw. On PTB-XL the ResNet-type and
   Inception-type CNNs led the benchmark.
2. **CNN front end plus attention or a transformer.** CinC 2020 winner (also fed hand-made
   features), CinC 2021 winner.
3. **2-D image CNN** for printed or photographed ECGs: EfficientNet-B3 (Sangha), ConvNeXt
   (CinC 2024).
4. **Pretrained transformers or state-space models, then fine-tuning** (Table 3). They pay
   off most when labels are few.
5. **Hand-made ECG features plus a classical model** still works for some targets (OMI,
   Al-Zaiti 2023; model type from memory).
6. **Multi-stage or ensemble systems for long recordings**: beat level, rhythm level, patient
   level (Johnson 2025, Singh 2022).
7. **Survival output instead of a yes or no** for risk over time (Sau 2024).

**Table 8. Preprocessing steps and what the evidence says. Sorted in pipeline order.**

| Step | What is done | Evidence that it matters | Check |
|---|---|---|---|
| Resample | bring every record to one rate: 100, 250, 400 or 500 Hz | 100 Hz about equal to 500 Hz on PTB-XL; 50 Hz still close; 64 Hz suspected too low once (Table 2) | abstract |
| Fixed length | crop or pad: 4,096 samples (about 10 s at 400 Hz) in the released model of Ribeiro 2020 ([model page](https://zenodo.org/record/3625017)); 5,000 samples for 10 s at 500 Hz; 5 s windows in ECG-FM | needed by the network, not shown to help by itself | abstract |
| Filter | band-pass (often about 0.5 to 40 Hz), notch at mains frequency | used by most of the top 15 CinC 2021 teams ([Cornely and Mirsky 2022](https://cinc.org/archives/2022/pdf/CinC2022-252.pdf)); but a controlled test found band-pass made no measurable difference ([Salimi 2023](https://arxiv.org/abs/2311.04229)). Hannun, Ribeiro and Attia are described as end to end on the raw signal; I did not confirm "no filter" in their methods. | abstract; "no filter": not confirmed |
| Scale | fixed unit scaling or per-record normalising | min-max normalising was slightly harmful in Salimi 2023; Ribeiro's model only rescales units | abstract |
| Lead choice | keep 12, keep the 8 independent ones, or cut out lead I | Table 2 | abstract; "8": memory |
| Augment | device-like noise; random lead masking; random crop, frequency dropout, cycle mask, channel mask (Lai 2023); image changes for paper ECGs (Sangha 2022) | noise: 0.72 to 0.87 AUC under noise (Khunte 2023). Which augmentation helps depends on the task ([Raghu 2022](https://proceedings.mlr.press/v174/raghu22a.html)) | abstract |
| Split | by patient, never by beat or by record; outside-site test | Table 2, last row | abstract |
| Beat segmentation (find R peaks, cut beats) | used for beat-type tasks on MIT-BIH and in Holter systems | not needed by the record-level models above | memory for the method; abstract for MIT-BIH split |

### 4. My reading (judgement, not a finding of any one paper)

1. **Pick the target device first.** It fixes leads, length, rate and noise, and so the
   input layer, the label granularity and the test set.
2. **The label source matters more than the architecture.** The "hidden disease" models
   (Table 5) all rest on large paired data: ECG plus echo or outcome, 45 thousand to more
   than 1 million patients. Where the abstract names the model, it is a plain CNN.
3. **Hospital 12-lead data is the training ground even for wearables**: cut out the lead,
   add device-like noise, then test on real device recordings and expect a drop (0.93 to
   0.885 for low EF).
4. **Sampling rate is the cheapest difference to remove.** Resampling to 100 to 250 Hz loses
   little for the tasks tested. I found no test for tasks that depend on very fine or very
   fast detail (pacemaker spikes, for example), so this is open.
5. **Lead count is a real but moderate loss; site shift is larger.** Rhythm tasks survive on
   one lead. I expect tasks that localise a heart attack or read chest-lead morphology to
   lose more; I found no head-to-head number for that today.
6. **For several devices at once**, lead-agnostic pretraining (random lead masking, lead
   embeddings) is the current answer; rate-and-length-agnostic models (AnyECG) are newer and
   I saw no independent test of them.
7. **Published AUCs are upper bounds.** Outside validation was lower every time I saw both
   numbers. Only Table 7 shows an effect on care.

### 5. Limits

- Abstracts and search snippets only; no full text opened. Methods details (filters, exact
  input sizes, layer counts) are the weakest part.
- Not confirmed today: the ECG-JEPA source paper; the journal of Elias 2022 and of Khurshid
  2022; which of two PMC links belongs to Raghunath 2021 and Khurshid 2022; the model type
  of Al-Zaiti 2023; the final published AUC of Herman 2024; the bandwidth numbers of the
  2007 guideline; the per-lead test scores of CinC 2021 (I have validation scores only).
- Versions disagree on some counts (PTB-XL records, Hannun patients, ECG-FM pretraining
  size 1.4 to 1.66 million). I gave the abstract's number.
- The search was one pass by one session. It favours well-known papers from a few groups
  (Mayo Clinic, Stanford, Yale, Geisinger, the Brazilian CODE group); it is not a
  systematic review.

### 6. Is ECG AI in an early phase? (follow-up question, same day, 3 more searches)

It depends on the task. My judgement, with the evidence behind it:

**Table 9. Maturity of ECG AI by kind of task. Sorted from most to least mature.**

| Kind of task | Stage | Evidence | Check |
|---|---|---|---|
| Rhythm reading (AF and other arrhythmias), also on single-lead devices | Mature: in products for years | First US regulator (FDA) clearance of a phone-based AF algorithm on 2014-08-21 ([AliveCor press release](https://alivecor.com/uk/press/press_release/alivecor-receives-first-fda-clearance-to-detect-a-serious-heart-condition-in-an-ecg-on-a-mobile-device)); technician-level or better results on 14,606 ambulatory recordings (Johnson 2025, Table 4) | secondary (company press release); abstract |
| Hidden-disease screening from 12 leads (low EF, HCM, future AF) | Early deployment: cleared and partly paid, not routine | FDA: Viz HCM in August 2023, Anumana low EF on 2023-09-28, Tempus ECG-AF on 2024-06-21, more in 2025 ([TCTMD](https://www.tctmd.com/news/fda-clears-first-ai-ecg-screening-tools-cv-care-whats-next-grabs), [FDA letter K232699](https://www.accessdata.fda.gov/cdrh_docs/pdf23/K232699.pdf), [K233549](https://fda.innolitics.com/device/K233549)). US Medicare payment rate for AI ECG analysis from 2025-01-01 ([Medical Economics](https://medicaleconomics.com/view/cms-sets-medicare-payment-for-ai-enabled-ecg-analysis-boosting-viz-ai-s-hcm-detection-tool)). I found no guideline that recommends routine use. | secondary (trade press); FDA records: abstract |
| Proof that it improves patient outcomes | Early: four trials, one with a death endpoint | Table 7 | abstract |
| Risk prediction (death, future events) | Research: validated in retrospect, one alert trial | Table 6; Lin 2024 in Table 7 | abstract |
| One pretrained model for any device, lead set and rate | Research: started about 2022, first independent benchmark in 2026 | Table 3 | abstract |

Not checked: the Apple Watch ECG app clearance (2018, memory) and the long history of rule-based
computer ECG reading in hospital machines (memory). The trade-press sources are close to the
companies; treat adoption claims as optimistic.

## Next

- Nothing is planned. If ECG becomes work for this project, it needs a discussion record
  first; this note would be its input.
- Cheap next step if wanted: open the full text of a shortlist (for example Hannun 2019,
  Ribeiro 2020, Khunte 2023, ECG-FM, the ICLR 2026 benchmark) and confirm the methods rows
  marked "not confirmed".
