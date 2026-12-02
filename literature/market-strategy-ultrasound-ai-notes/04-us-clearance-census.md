# Note 04: census of ultrasound AI cleared in the United States, from the regulator's own data

Part of version 2 of the [market and strategy study](../market-strategy-ultrasound-ai-study-v2.md)
(ultrasound AI market, staged plan from dataset to sales), written 2026-12-01 by Claude (Fable 5.2).

Everything in this note is **primary data read and counted by me** on 2026-12-01, unless a line
says otherwise. Terms: "510(k)" is the US clearance route for a device similar to one already on
the market; "De Novo" is the route for a new kind of low-to-moderate-risk device; a "product code"
is the regulator's three-letter device type; a "predicate" is the earlier device a new one claims
to be similar to.

## 1. Sources and method

- **The list.** The US Food and Drug Administration (FDA) publishes a list of AI-enabled medical
  devices ([list page](https://www.fda.gov/medical-devices/artificial-intelligence-enabled-medical-devices/list-artificial-intelligence-enabled-medical-devices)).
  The page fetched on 2026-12-01 holds 1,614 entries; the latest decision date is 2026-06-29. The
  FDA states that the list is not complete: devices are found mainly by AI words in their public
  summaries.
- **The database.** The FDA's open device database ([openFDA](https://open.fda.gov/apis/device/510k/),
  last updated 2026-11-23) gave, for all 1,553 entries with a 510(k) number: date received, decision
  date, applicant country and clearance type; and the official definition of each of the 181
  product codes on the list.
- **Which entries count as ultrasound.** (a) All entries under product codes defined as ultrasound
  devices: IYN and IYO (ultrasound imaging systems), OBJ (ultrasound catheter), QRG (ultrasound
  nerve-block assist), SGH (ultrasound for vascular access): 141 entries. (b) Software entries under
  general imaging codes that I checked by name one by one (heart ultrasound software, breast and
  thyroid ultrasound diagnosis aids, scan-guidance software and so on): 76 entries. A software
  product with no ultrasound word in its name may have been missed, so every count is "at least".
- **Clearance summaries.** 27 public summaries were downloaded: 12 read for study sizes and
  predicates (Section 6), 12 of the large makers' machines, searched for abdominal AI functions
  ([note 06](06-competitors-abdominal-liver.md), competitors), and 3 of one handheld maker's AI
  platform. They are in the document index
  ([papers README](../market-strategy-ultrasound-ai-papers/README.md)).
- Scripts and raw files are in the session's temporary folder, not in the repo.

## 2. Size and growth

Table 1. Entries on the FDA list of AI-enabled devices by decision year, all devices and ultrasound
(n = 1,614; 2026 covers decisions to 29 June only).

| Decision year | All AI-enabled devices | Ultrasound AI (systems and software) | Ultrasound share |
|---|---:|---:|---:|
| 2020 | 114 | 19 | 17% |
| 2021 | 129 | 16 | 12% |
| 2022 | 162 | 22 | 14% |
| 2023 | 226 | 29 | 13% |
| 2024 | 235 | 38 | 16% |
| 2025 | 335 | 54 | 16% |
| 2026 (to 29 June) | 181 | 26 | 14% |
| All years | 1,614 | 217 | 13.4% |

- Radiology is the lead review panel for 1,230 of 1,614 entries (76.2%).
- Ultrasound AI clearances grew from 29 (2023) to 54 (2025), by 86% in two years.

## 3. Who holds the clearances

Table 2. Ultrasound systems with AI functions on the FDA list, by maker (n = 141 entries under the
ultrasound device product codes).

| Maker | Entries | Maker | Entries |
|---|---:|---|---:|
| GE HealthCare (with BK Medical) | 40 | Butterfly | 4 |
| Philips | 25 | EchoNous | 4 |
| Samsung Medison | 18 | Sonio | 3 |
| Clarius | 7 | Sonic Incytes, Diagnoly, United Imaging, Intelligent Ultrasound, Edgecare | 2 each |
| Siemens Healthineers | 5 | Mindray, SonoScape, Fujifilm and 12 others | 1 each |
| Esaote | 5 | | |
| Canon | 5 | | |

Reading: three makers (GE HealthCare, Philips, Samsung Medison) hold 83 of 141 system entries
(59%). The large Chinese makers are almost absent from this list (Mindray 1, SonoScape 1,
United Imaging 2), although they sell machines in the United States. Either their AI functions are
not described as AI in their summaries, or they have few such functions cleared there. This fits
the idea that makers below the top three need AI partners, but it does not prove it.

Table 3. Stand-alone and add-on ultrasound AI software on the FDA list, by body area (n = 76
entries, 29 applicants).

| Body area | Entries | Examples of applicants |
|---|---:|---|
| Heart | 47 | DiA Imaging Analysis (10), Caption Health (5), Ultromics (5), Us2.ai (3), UltraSight (3), GE HealthCare |
| Pregnancy and fertility | 9 | BrightHeart (5), Sonio (2), Ultrasound AI, Cycle Clarity |
| Breast and thyroid | 7 | Koios Medical (3), See-Mode, TaiHao Medical, QView Medical, Medo |
| Several areas or platform | 6 | Exo (3), Clarius, Philips, Canon |
| Muscle, bone and nerve | 2 | Medo, Clarius |
| Bladder | 2 | Exo, Clarius |
| Lung, prostate, vessels | 1 each | Exo, Clarius, See-Mode |
| **Liver, kidney, gallbladder (dedicated software)** | **0** | none; one platform entry (Exo, 2026-02-24) scores the quality of abdominal views |

**Finding 1. No software on the list is dedicated to liver, kidney or gallbladder.** The abdomen
appears in one platform entry: Exo's AI Platform 2.2 (cleared 2026-02-24) extends its live quality
score to abdominal upper-quadrant and pelvic views on the maker's own handheld. Liver appears
otherwise only inside dedicated devices (Table 7). The database search of 2026-12-01 for liver,
kidney, gallbladder and abdomen words in device names since 2019 agrees: the hits are bladder
scanners, CT and MRI software, and the liver devices of Table 7.

Table 4. Country of the applicant for ultrasound AI entries with a 510(k) number (n = 212; the
other 5 entries are De Novo or full-approval decisions).

| Country | All ultrasound AI | Software only | Country | All ultrasound AI | Software only |
|---|---:|---:|---|---:|---:|
| United States | 109 | 24 | Japan | 6 | 1 |
| South Korea | 20 | 0 | Italy | 5 | 0 |
| Canada | 18 | 7 | Singapore | 5 | 5 |
| France | 14 | 9 | China | 4 | 0 |
| Israel | 14 | 14 | Denmark, Lithuania, Germany, Turkey, Australia, Taiwan | 1 to 3 each | |
| United Kingdom | 7 | 6 | | | |

Reading: small foreign firms do obtain US clearance. Examples seen in the data: a Vietnamese firm
(liver segmentation on CT, December 2024), a firm based in Dubai (kidney volume on CT, September
2026, 117 days from filing to decision, filed through a US consultant), firms from Lithuania and
Turkey.

## 4. How long a clearance takes

Table 5. Days from the date the FDA received a 510(k) to its decision, for entries on the AI list
decided in 2024 to 2026 (calendar days, including time the file was on hold).

| Group | n | Median | 25th to 75th percentile | 90th percentile |
|---|---:|---:|---:|---:|
| All AI-enabled devices | 730 | 144 | 99 to 212 | 265 |
| Ultrasound AI, all | 117 | 119 | 91 to 172 | 245 |
| Ultrasound AI software | 41 | 119 | 91 to 159 | 219 |
| Ultrasound systems with AI | 76 | 120 | 89 to 175 | 261 |
| Product code QIH (image processing software) | 204 | 138 | 95 to 210 | 260 |
| Product code MYN (detection aid) | 20 | 201 | 138 to 266 | 271 |
| Product code QJU (AI-guided scanning) | 4 | 154 | 110 to 224 | n too small |

- Of 117 ultrasound AI clearances in 2024 to 2026, 99 were "traditional" filings and 17 "special"
  (a shorter route for changes to the maker's own device); 1 used an outside reviewer.
- **Finding 2. The review itself is about 4 months in the middle case and about 8 months in the
  slow case.** The work before filing (quality system, studies) is the long part, not the review.

## 5. The route for scan guidance now covers new body areas

Product code QJU ("image acquisition and/or optimization guided by artificial intelligence") was
created by the De Novo decision for Caption Guidance (heart scans, February 2020). All ten
decisions under it, from the database on 2026-12-01:

| Decision | Device | Applicant | Body area |
|---|---|---|---|
| 2020-02-07 | Caption Guidance (De Novo) | Bay Labs (Caption Health), US | Heart |
| 2020-04-16, 2020-09-18 | Caption Guidance | Caption Health, US | Heart |
| 2023-07-24 | UltraSight AI Guidance | UltraSight, Israel | Heart |
| 2025-01-15 | Cardiac Guidance | Caption Health (GE HealthCare), US | Heart |
| 2025-04-04, 2026-06-03 | HeartFocus | DESKi, France | Heart |
| 2025-12-17 | UltraSight Guidance | UltraSight, Israel | Heart |
| 2026-07-15 | ThinkSono Guidance | ThinkSono, Germany | Leg veins (clot detection pathway) |
| 2026-10-02 | Lung Guidance | GE HealthCare, US | Lung |

**Finding 3. Guidance for a new body area was cleared twice in 2026 with the heart device as
predicate** (ThinkSono Guidance for leg veins and GE Lung Guidance both name Caption Guidance,
DEN190040, as predicate). No abdominal guidance device has been cleared. An abdominal guidance
product would follow the same route.

**Finding 4. A planned-change approval is real for this device type.** The clearance letter of
HeartFocus (April 2025) states that the decision "also included the review and clearance of your
Predetermined Change Control Plan". So a guidance product can be cleared together with a plan for
later model updates.

## 6. What evidence comparable cleared devices used

Table 6. Study sizes stated in the public clearance summaries of comparable ultrasound AI devices
(read in the downloaded summaries; "n/s" = not stated in the summary).

| Device, number, year | Type of claim | Training data stated | Main clinical evidence stated |
|---|---|---|---|
| Caption Guidance, DEN190040, 2020 | Guides nurses to take heart views | n/s | 8 nurses, each scanning 30 patients (240 patients); a second study with 50 patients |
| HeartFocus, K242807, 2025 | Guides novices to take heart views; with change plan | 1,483 patients, 1,204,113 images | 240 patients (120 France, 120 US); 8 nurses with 30 patients each; test set 290 patients; usability study with 31 people |
| ThinkSono Guidance, K260338, 2026 | Guides non-ultrasound staff to scan leg veins | 281,534 labelled images from 520 exams | US study: 594 patients, 5 sites, 67 confirmed clots; all studies: 1,691 patients, 24 sites; sensitivity 92.9% (95% CI 86.3 to 96.4) |
| Lung Guidance (GE), K261042, 2026 | Guides staff to take lung views | n/s | 63 patients, 2 US sites, 14 users; bench test on 3,078 frames from 20 patients |
| Lung AI (Exo), K243239, 2025 | Detection aid for fluid and consolidation | data from 1,036 patients (Canada, US, South America) | Reader study: 6 readers, 748 cases each; AUC for fluid 0.93 unaided, 0.96 aided |
| Clarius AI, K222406, 2023 | Outlines and measures a tendon | 20,287 images | 73 subjects |
| AI Platform 2.2 (Exo), K260217, 2026 | Live quality score for abdominal views (upper quadrants, pelvic), added to heart and lung | n/s | 184 patients, 200 clips, 29,371 frames, several makers' machines; agreement with experienced sonographers 0.94 for frames and 0.95 for clips (intraclass correlation). The earlier version was also tested in live use by 26 users, 18 of them novices with two hours of training |
| Velacur ONE, K251728, 2025 | Liver stiffness, attenuation, fat fraction; optional machine-learning overlay showing the liver | n/s | Bench comparison with the maker's earlier device; fat fraction validated against MRI fat fraction |
| FattaLab (Eieling), K253221, 2026 | Liver attenuation measurement | none (not AI) | Comparison with the maker's earlier device |

**Finding 5. The evidence scales with the claim.**

- A tool that outlines and measures (product code QIH): tens of subjects (73 in the Clarius case).
- A tool that scores scan quality (QIH): 184 patients and 200 clips (Exo).
- A tool that guides scanning (QJU): 63 to about 600 patients, 2 to 5 sites, 8 to 14 users.
- A tool that helps detect a finding (MYN): about 750 cases and a reader study with 6 readers.
- A number that claims to measure fat: comparison with MRI fat fraction.

The team's present data (still images, readers' labels, no outside reference) could support
training for the first two kinds. The clinical evidence must be collected fresh in every case.

## 7. Liver ultrasound devices cleared in the United States

Table 7. Dedicated liver ultrasound devices in the database, 2015 to 2026 (product codes IYO and
IYN; from the database search of 2026-12-01).

| Maker (country) | Device | Clearances found | Claim |
|---|---|---|---|
| Echosens (France) | FibroScan family | 10, from 2015 to 2023 | Stiffness and attenuation |
| Sonic Incytes (Canada) | Liver Incytes, Velacur, Velacur ONE | 5, from 2020 to 2025-06-26 | Stiffness, attenuation, fat fraction; liver overlay by machine learning |
| E-Scopics (France) | ES1, ES Series (Hepatoscope) | 4, from 2022 to 2026-06-09 | Stiffness, attenuation, fat fraction index |
| Eieling Technology (China) | Liverscan (two models), FattaLab | 3, from 2024 to 2026-02-06 | Portable stiffness; liver fat by attenuation |

- Oncoustics (Canada, AI on raw ultrasound signals for liver disease) has **no** clearance in the
  database as of 2026-11-23.
- Reading: the "measure liver fat and stiffness" claim is occupied by four device makers, the newest
  a low-cost Chinese entrant. None of them reads fat from the ordinary image of a general-purpose
  machine, and none flags kidney or gallbladder findings.

## 8. Limits

- The FDA list is incomplete by its own statement, and ends in June 2026. The database adds dates
  and applicants but has no field for imaging type, so ultrasound software was found by name.
- AI functions inside the machines of the large makers are counted as one entry per clearance, not
  per function. Abdominal functions of those machines (organ labels, automatic measurements) are
  not visible in these counts; note 06 lists what was found about them.
- The United States only. No comparable open data was found for the EU, Japan, Korea or China.
- Review days include hold time and exclude the months of preparation before filing.
