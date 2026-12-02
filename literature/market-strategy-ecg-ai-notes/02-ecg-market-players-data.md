# Note 02: ECG AI market size, players, evidence, open data and open models, with sources

Part of the [market and strategy study for ECG AI next to ultrasound AI](../market-strategy-ecg-ai-study.md)
(whether and how the team adds ECG AI, staged plan for both), written 2026-12-01 by Claude (Fable 5.2).
ECG = electrocardiogram, the recording of the heart's electrical signal.

Evidence marks, as in the study: **[P]** primary page read on 2026-12-01 through the page-fetch tool,
wording quoted here; **[S]** web-search summary of the linked page, page not opened by me; **[A]** my
assumption; **[M]** memory, unverified. Every line below is [S] unless marked. Figures in press
releases are the companies' own claims.

## 1. Market size

Table 1. Published estimates for 2025 of the markets around ECG (US dollars; each firm defines its
segment differently, so no figure should be quoted alone).

| Segment | 2025 estimates | Growth per year claimed | Links |
|---|---|---|---|
| AI analysis of ECG (software) | $2.0B; $2.1B; $2.5B (three firms). A fourth gives $1.4B for 2024 | 19% to 21% | [Business Research Company](https://www.researchandmarkets.com/reports/6226536/ai-electrocardiogram-ecg-analysis-market-report), [MarketIntelo](https://marketintelo.com/report/ecg-interpretation-ai-market), [Verified Market Research](https://www.verifiedmarketresearch.com/product/ai-ecg-analysis-market/), [Spherical Insights](https://www.sphericalinsights.com/reports/artificial-intelligence-ai-electrocardiogram-ecg-market) |
| ECG machines and their management software | $6.5B to $9.2B (five firms; the highest, $9.19B by MarketsandMarkets, has no clean link); machines for the resting ECG about 55% of one estimate | about 7% | [Persistence](https://www.persistencemarketresearch.com/article/ecg-device-market.asp), [Emergen](https://emergenresearch.com/industry-report/ecg-equipment-management-systems-market), [Research Nester](https://www.researchnester.com/reports/ecg-equipment-and-management-systems-market/7423), [360iResearch](https://giiresearch.com/report/ires1589696-electrocardiogram-equipment-market-by-product.html) |
| Heart monitoring outside the hospital (worn recorders, patches, telemetry) | $6.6B to $8.4B (three estimates); patches and worn recorders alone $2.4B | 7% to 10% | [Fortune Business Insights](https://www.fortunebusinessinsights.com/ambulatory-cardiac-monitoring-devices-market-116740), [Precedence](https://rss.globenewswire.com/news-release/2025/11/21/3192822/0/en/Cardiac-Arrhythmia-Monitoring-Devices-Market-Size-Worth-USD-15-01-Bn-by-2034.html), [360iResearch](https://www.giiresearch.com/report/ires1853659-ecg-patch-holter-monitor-market-by-product-end.html) |

For comparison, from the ultrasound study ([note 02 of that study](../market-strategy-ultrasound-ai-notes/02-market-players-features.md),
Section 1): AI in ultrasound $1.0B to $2.6B, ultrasound machines $7.1B to $12.3B. The two fields are
of the same order of size in both software and machines.

- A commonly repeated figure is more than 300 million ECGs recorded per year worldwide
  ([GE HealthCare article](https://www.gehealthcare.com/en/insights/article/retrospective-analysis-of-ecg-data-supports-cardiologists-clinical-judgment)).
  The sources trace back to one citation; treat it as an order of size.
- **The largest pure player**: iRhythm (worn ECG patch plus reading service) guides to revenue of
  $890M to $895M for 2026; third-quarter 2026 revenue $221.6M, up 14.9% on the year before; gross
  margin 74.2%; net loss $29.9M in the quarter; bought the patch maker VitalConnect in October 2026
  ([company release filed with the US securities regulator](https://www.sec.gov/Archives/edgar/data/0001388658/000138865826000093/irtcq32026ex991pressrelease.htm)).
  Reading [A]: the money in remote ECG is earned by a device and a service, not by software alone,
  and even the leader does not yet earn a profit.

## 2. Regulatory counts as a market signal (United States)

- More than 1,600 AI-enabled devices on the US regulator's list by September 2026
  ([FDA page](https://www.fda.gov/medical-devices/digital-health-center-excellence/artificial-intelligence-enabled-medical-devices)).
  At March 2026: 146 entries under cardiology and 69 more for heart imaging, second to radiology
  ([Cardiovascular Business](https://cardiovascularbusiness.com/topics/artificial-intelligence/cardiology-healthcare-specialty-fda-cleared-ai)).
- One analyst count: 97 heart-related AI software clearances from 2006 to the first quarter of 2026,
  of which 48 (about half) read ECG waveforms
  ([Innolitics](https://innolitics.com/articles/cardiology-ai-signals-over-pixels/)).
- A new device type for AI ECG models was created in September 2026, when the regulator granted a
  "De Novo" request (the route for a new kind of device) to Powerful Medical for a model that reads
  a 12-lead ECG for a blocked heart artery
  ([MPO](https://www.mpo-mag.com/breaking-news/powerful-medicals-queen-of-hearts-ai-ecg-model-wins-fda-de-novo-nod/);
  the company's own release refused my fetch). Later products of the same kind can use the shorter
  510(k) route.
- Not done here: a count from the regulator's own database, as note 04 of the ultrasound study did
  for ultrasound AI. It would replace the analyst count above.

## 3. Players

Table 2. Player groups in ECG AI, with examples and what each means for the team (last column is [A]).

| Group | Examples | What they have | Meaning for the team |
|---|---|---|---|
| Remote monitoring services | iRhythm (Section 1); Philips (bought BioTelemetry and Cardiologs) [M]; Boston Scientific, Baxter [M] | Own patch, own reading centre, payer contracts | Not a field for a two-person team |
| Hidden-disease detection from the 12-lead ECG | Anumana (heart muscle weakness 2023, lung pressure March 2026, amyloid heart disease April 2026, validated on 25,525 patients in four US health systems) ([release](https://www.businesswire.com/news/home/20260407941653/en/Anumana-Receives-First-and-Only-FDA-Clearance-for-ECG-AI-Cardiac-Amyloidosis-Algorithm-Using-a-Standard-12-Lead-ECG)); Tempus (clearances for rhythm risk, weak heart muscle July 2025, lung pressure) ([release](https://www.businesswire.com/news/home/20250716917042/en)); Pathway Labs "EchoNext" (cleared June 2026 for six conditions; built on more than 700,000 ECG and heart-ultrasound pairs; raised $8.5M) ([hospital release](https://www.nyp.org/news/ai-tool-developed-at-newyork-presbyterian-and-columbia-to-detect-hidden-heart-disease-receives-fda-approval), [trade press](https://cardiovascularbusiness.com/topics/clinical/structural-heart-disease/ai-company-founded-cardiologist-gains-fda-clearance-raises-85m)); Viz.ai (thick heart muscle) | Hospital records that link each ECG to a heart ultrasound result | The team has no such records. Entry only with a hospital partner, and with local-population validation as the angle |
| Emergency reading (heart attack) | Powerful Medical "PMcardio": reads paper, scan, photo or digital ECG; De Novo September 2026; grant of more than €40M in 2025 ([grant](https://www.medtechdive.com/press-release/20250729-powerful-medical-receives-40-million-non-dilutive-grant-to-accelerate-earl-1/)) | Strong evidence, public money | Sets the bar for photo reading in rich markets |
| Handheld and consumer ECG | AliveCor: 39 cleared findings on its pocket 12-lead device (January 2026), European mark April 2026, a US chronic-care programme entry September 2026 ([release](https://alivecor.com/press/press_release/alivecor-announces-fda-clearance-new-cardiac-determinations-kardia-12l-ecg-system)); Samsung watch with a weak-heart-muscle check approved in Korea, algorithm by Medical AI ([Samsung](https://news.samsung.com/global/samsungs-breakthrough-wearable-technologies-driven-by-innovation-and-collaboration), [report](https://www.notebookcheck.net/Samsung-s-smartwatch-gains-regulatory-approval-for-LVSD-detection-while-Brainwave-EEG-stays-in-prototype-phase.1133136.0.html)); Apple [M] | The wrist and the pocket | Possible buyers of algorithms; not competitors to face |
| Korean vendors | Seers (patient monitoring and patch; first-half 2026 revenue KRW 60.9B, operating profit KRW 26.8B, then a 70% fall of its main line in the third quarter) ([first half](https://en.edaily.co.kr/news/eda202608135231/), [third quarter](https://www.globalnewstop.com/news/articleView.html?idxno=5587)); ARPI "ECG Buddy" (reads ECG photos by phone) ([product page](https://www.arpi.ai/en/products/ecg-buddy)); Medical AI; VUNO [M]; DeepCardio ([notice](https://www.manilatimes.net/2026/10/12/tmt-newswire/pr-newswire/three-korean-deep-tech-firms-seek-singapore-partners-in-october/2443431)); Wellysis (patch) | Home approvals, export deals to the Gulf (note 03) | Model to copy, and partners or rivals in Southeast Asia |
| Low-price volume services | Tricog (India; reading service for about 12,000 hospitals; about Rs 50, $0.6, per test; investor Omron; called a Singapore firm by Singapore's development agency) ([agency page](https://www.edb.gov.sg/en/business-insights/insights/omron-to-push-ai-powered-remote-ecg-diagnosis-in-india-with-singapore-firm.html), [trade press](https://biospectrumindia.com/news/16/27706/omron-healthcare-and-tricog-health-strengthen-collaboration-in-india-with-tricog-cardiocheck.html)); Lepu (China; approvals in China 2022, US 2020, Europe 2019) ([Yicai](https://yicaiglobal.com/news/lepu-medical-technology-ai-ecg-tracker-gains-us-fda-seal)) | Scale at very low price | Price floor in India and China |
| Algorithm suppliers to device makers | B-Secur (licenses ECG algorithms through chip makers; US clearances 2021 and later) ([release](https://www.businesswire.com/news/home/20210204005440/en/B-Secur-Receives-FDA-Regulatory-Clearance-For-Its-HeartKey-EKGECG-Technology)); AccurKardia (engine for the Wellysis patch in the US, July 2026) ([trade press](https://www.dicardiology.com/content/accurkardia-wellysis-sign-deal-provide-cardiac-monitoring-us)); Medicalgorithmics; Cardiomatics; Idoven (Europe, 17 disease models, class IIa) ([site](https://idoven.ai/)) | Cleared rhythm engines, ready to embed | The supplier seat is taken for rhythm; open for regional approvals and for bundles |
| Platforms that list others' algorithms | Philips ECG AI marketplace, opened July 2025 with Anumana as first partner ([Philips](https://www.usa.philips.com/about/news-and-insights/press-release/philips-launches-ecg-ai-marketplace-to-enhance-early-cardiac-diagnosis)); AliveCor with PulseAI for other makers' wearables in 2027 ([release](https://www.hmpgloballearningnetwork.com/site/eplab/press-release/alivecor-and-pulseai-partner-bring-advanced-cardiac-ai-determinations-and)) | Access to installed machines | A later sales channel in the US and Europe |
| Machine makers in Japan | Fukuda Denshi: a model that estimates rhythm-disorder risk from a normal-looking ECG, described as the first approved AI ECG in Japan ([sponsored feature](https://www.nature.com/articles/d42473-025-00428-9)); Omron (investor in Tricog) | Home market, hospitals, health checks | Partner candidates for Japan |

**Funding in 2026**, single rounds found (no sector total was found): Pathway Labs $8.5M; HEARTio
$4.25M ([report](https://hitconsultant.net/2026/03/16/heartio-4m-seed-funding-ecgio-ai-cardiology-fda/));
Cardiovolt £1.4M ([university news](https://www.imperial.ac.uk/news/articles/admin-services/enterprise/2026/cardiovoltai-turns-heart-traces-into-powerful-diagnostic-tools/));
Kardi Ai CZK 130M at a valuation of CZK 600M ([report](https://unite.ai/kardi-ai-raises-czk-130m-series-a-at-czk-600m-to-expand-ai-ecg-monitoring)).
Reading [A]: new ECG AI firms still raise money, in small rounds.

**A warning case**: HeartSciences (ECG device with AI, listed in the US) reported no meaningful
revenue, $3.4M cash and an accumulated loss of $82.5M at 31 January 2026, with its clearance still
pending ([results](https://finviz.com/news/337676/heartsciences-reports-fiscal-third-quarter-2026-financial-results-and-provides-business-update)).

## 4. Clinical evidence

- **Detection improves**: a trial in 22,641 adults in primary care found more new diagnoses of weak
  heart muscle when doctors saw the AI result (2.1% against 1.6%, odds ratio 1.32)
  (Yao et al., *Nat Med* 2021, [doi:10.1038/s41591-021-01335-4](https://doi.org/10.1038/s41591-021-01335-4)).
- **Deaths fall in one trial**: in 15,965 hospital patients, an AI ECG alert to the doctor went with
  fewer deaths from any cause within 90 days (3.6% against 4.3%)
  (Lin et al., *Nat Med* 2024, [doi:10.1038/s41591-024-02961-4](https://doi.org/10.1038/s41591-024-02961-4);
  the abstract page refused my fetch, so this stays [S]).
- **Use in daily practice is the weak point**: a trial of an AI stethoscope with ECG in 205 general
  practices in the UK (more than 1.5 million registered patients) missed its main goal, with low
  use named as a reason; among patients actually examined, heart failure was found 2.3 times as
  often; two thirds of the patients flagged for suspected heart failure did not have it
  ([university news](https://www.imperial.ac.uk/news/articles/medicine/nhli/2026/ai-enabled-stethoscopes-show-promise-for-improving-diagnosis-of-cardiovascular-conditions-uk-trial-finds/)).
- **ECG carries liver information**: a Mayo Clinic model separated 5,212 patients with advanced
  cirrhosis from 20,728 controls (area under the curve 0.90); in 2025 its score added to the
  prediction of outcomes, with an outside group of 341 patients
  ([Mayo, model](https://www.mayoclinic.org/medical-professionals/digestive-diseases/news/convolutional-neural-network-detects-and-estimates-severity-of-cirrhosis-using-ecg-findings/mac-20533508),
  [Mayo, outcomes](https://www.mayoclinic.org/medical-professionals/digestive-diseases/news/ai-based-ace-score-accurately-predicts-decompensation-and-liver-outcomes-in-patients-diagnosed-with-cirrhosis/mac-20593551)).
  Research stage; a trial is registered ([NCT05782283](https://clinicaltrials.gov/study/NCT05782283)).

Compared with ultrasound AI [A]: no randomised trial of this kind was found for abdominal
ultrasound AI in the ultrasound study. ECG AI has the stronger evidence base.

## 5. Open data a newcomer can start from

Table 3. Public ECG datasets, their size and licence (12-lead recordings of about 10 seconds unless
stated).

| Dataset | Size | Licence as stated on the page | Mark | Commercial use, my reading [A] |
|---|---|---|---|---|
| [PTB-XL](https://physionet.org/content/ptb-xl/1.0.3/) (Germany) | 21,799 records, 18,869 patients | "Creative Commons Attribution 4.0 International Public License" | [P] | Allowed with credit |
| [MIMIC-IV-ECG](https://physionet.org/content/mimic-iv-ecg/1.0/) (US hospital) | about 800,000 ECGs, nearly 160,000 patients | "Open Data Commons Open Database License v1.0"; "Anyone can access the files" | [P] | Allowed; share-alike duties for derived databases need a lawyer's reading. The linked hospital records are under a stricter licence [S] |
| [CODE-15%](https://zenodo.org/records/4916206) (Brazil) | 345,779 exams, 233,770 patients | "Creative Commons Attribution 4.0 International" | [P] | Allowed with credit |
| [Harvard-Emory ECG Database](https://registry.opendata.aws/bdsp-heedb) (US) | 10,608,417 ECGs, 1,818,247 patients [S] | "BDSP Restricted Health Data License 1.0.0", controlled access; two preprint versions name two other licences [S] | [P] for the listing | Treat as not cleared |
| Brazilian tele-ECG network set ([paper](https://arxiv.org/pdf/2511.15632v1.pdf)) | 2,735,269 ECGs, 2,093,807 patients | not checked | [S] | Unknown |
| [ECG image database](https://arxiv.org/pdf/2409.16612) (photos and scans of printed ECGs) | 35,595 images of 1,977 records | not checked | [S] | Unknown; a free generator of synthetic ECG images exists ([challenge page](https://moody-challenge.physionet.org/2024/)) |

- The three sets read as allowing commercial use hold about 1.17 million ECGs together (my sum).
  The team's ultrasound dataset holds 29,468 images.
- Reading [A]: raw ECG data is not scarce, and public data with clear licences exists, unlike the
  team's ultrasound data, whose rights are unknown. The scarce data is the ECG **linked to an
  outcome** (heart ultrasound result, lab value, later diagnosis) from the population where the
  product will be sold.

## 6. Open models

- **ECG-FM** (University of Toronto group): code and weights public; model card states "License: mit" [P]
  ([model card](https://huggingface.co/wanglab/ecg-fm), [paper](https://pubmed.ncbi.nlm.nih.gov/41113504/)).
- **ECGFounder** (trained on about 10.7 million ECGs of the Harvard-Emory database): model card
  states "License: mit" [P] ([model card](https://huggingface.co/PKUDigitalHealth/ECGFounder),
  [paper](https://arxiv.org/abs/2410.04133)). The training data sits under a restricted licence
  (Table 3), so the use of these weights in a product needs a legal check [A].
- **HuBERT-ECG** (9.1 million ECGs): weights public; licence not checked
  ([benchmark paper](https://arxiv.org/abs/2509.25095), which also notes that many published ECG
  models release no weights).
- Open digitisers turn photos or scans of printed ECGs back into signals
  ([paper](https://arxiv.org/pdf/2510.19590)); the 2024 PhysioNet challenge on this task had 62 teams.
- A 2026 preprint studies moving a hospital-trained model to point-of-care devices without new
  labels ([arXiv 2608.03690](https://arxiv.org/pdf/2608.03690)).

Reading [A]: a first ECG model costs weeks, not years. This is the same for every entrant, so it is
a reason for low cost, not for advantage.

## 7. Not found or not checked

- A sector total for ECG AI funding or deals; any purchase of an ECG AI firm in 2025 or 2026 with a
  disclosed price.
- Prices of competing ECG AI products, apart from the Indian per-test figure.
- Licences of the Brazilian network set, the ECG image database and HuBERT-ECG.
- The full licence texts (only the licence names on the pages were read).
- Whether any product combines ECG AI and abdominal ultrasound AI for health checks. None was seen
  in 50 searches, which is not proof that none exists.
