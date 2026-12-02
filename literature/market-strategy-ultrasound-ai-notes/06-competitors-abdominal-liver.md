# Note 06: who already does AI for abdominal and liver ultrasound, and what is left open

Part of version 2 of the [market and strategy study](../market-strategy-ultrasound-ai-study-v2.md)
(ultrasound AI market, staged plan from dataset to sales), written 2026-12-02 by Claude (Fable 5.2).

Evidence marks, as in the study: **[P]** primary data or document read by me (mostly US clearance
summaries and the regulator's database; see [note 04](04-us-clearance-census.md), the census of
ultrasound AI cleared in the United States); **[S]** web-search summary of the linked page, page not
opened by me; **[A]** my assumption. Company statements about their own products are claims, not
tested facts.

**This note corrects version 1.** Version 1 said that AI for liver cancer screening by ultrasound
was "research only" and treated abdominal AI as an open field. That was too optimistic. The large
machine makers already ship abdominal organ recognition, automatic abdominal measurements, liver
fat tools and, in one case, live flagging of liver lesions. What is open is narrower; Section 5
states it.

## 1. Large machine makers

Table 1. Abdominal and liver AI functions of the large ultrasound makers, as found on 2026-12-01
and 2026-12-02 ("on the AI list" = entries on the US regulator's list of AI-enabled devices to June
2026, counted in note 04).

| Maker | On the AI list | Abdominal or liver function | Evidence in the source |
|---|---:|---|---|
| GE HealthCare | 40 | **Auto Abdominal Color Assistant 2.0**: recognises aorta, kidney, liver, spleen and vena cava, gallbladder and bladder, pancreas | US summary K251985 (October 2025): tested on **49 people and 1,186 labelled images**, all from the United States; accuracy 94.8%, sensitivity 0.91, specificity 0.98, overlap score 0.82 [P] |
| | | **Auto Abdominal Measure Assistant**: kidney, aorta and common bile duct measurements | Same summary: aorta measurement accuracy 86.9% to 92.9%; bile duct 59.9% without the manual scroll aid [P] |
| | | **Fat fraction tool (UGFF)** on its general imaging line (February 2026) and on a mid-range model (October 2026) | Company release [S] ([AuntMinnie](https://www.auntminnie.com/clinical-news/ultrasound/news/15818128/ge-healthcare-ge-healthcare-launches-new-ultrasound-systems)) |
| | | **Open platform** that lets third-party applications run on its general imaging machines (expanded February 2026); a partner's breast AI and a thyroid suite already run there | Company release and trade press [S] |
| | | **Lung Guidance** for non-expert users (cleared 2026-10-02) | Database and summary K261042 [P] |
| Samsung Medison | 18 | **Live LiverAssist**: marks areas that may hold a focal liver lesion during the scan. **Deep USFF**: AI-based liver fat fraction, with a stated high correlation to MRI | Company material and coverage of two 2026 congresses [S] ([Samsung newsroom](https://news.samsung.com/in/samsung-launches-r20-ultrasound-system-redefining-general-imaging-with-next-gen-ai), [Applied Radiology](https://www.appliedradiology.com/news/samsung-healthcare-unveils-innovations-in-radiography-and-ultrasound-at-rsna-2026)). The machine was cleared in the United States on 2024-10-11 (K241971); **that summary names deep learning only for pregnancy functions, not these liver functions** [P] |
| Philips | 25 | Not found in what I read | Its 2026 summary K261211 has no AI wording [P] |
| Siemens Healthineers | 5 | **AI Abdomen**: names organs while scanning; measures gallbladder wall, bile duct, organ size | Company page, no clearance status [S] ([Siemens](https://www.siemens-healthineers.com/ultrasound/news-stories/accelerate-accuracy-with-ai-abdomen-ultrasound)); its 2026 summary K260844 lists heart AI only [P] |
| Canon | 5 | A deep-learning image filter; no abdominal recognition found | Summary K252074 [P] |
| Mindray | 1 | **Hepatus** line of liver machines (stiffness), cleared in the United States on 2025-12-03; "Smart" tools for breast, thyroid and liver stiffness on its premium machine | Database and summary K251601 [P]; company pages [S]. Mindray had 18 US ultrasound clearances in 2024 to 2026, so the AI list undercounts it |
| Fujifilm (Sonosite) | 1 | Not found | 4 US clearances in 2025 and 2026 [P] |
| United Imaging | 2 | New ultrasound lines with AI functions, cleared May 2026 | Database [P] |

**Reading.**

1. Organ recognition and automatic measurement in the abdomen are **already standard on the newest
   machines of at least two large makers**, and the feature is described to buyers as a time saver
   (GE claims 65% faster measurements and 80% fewer key presses, by its own test [S]).
2. **Liver fat is a feature race.** GE, Samsung and Siemens have fat tools; Mindray sells dedicated
   liver machines; four device makers sell dedicated liver devices (Section 3).
3. **The evidence bar for such an embedded function was low**: 49 people and 1,186 images for the
   organ recognition of the market leader. The team's dataset has 18,028 crops with a liver outline
   and 11,352 with a kidney outline ([note 01](01-own-dataset-position.md), own dataset position).
   Test data for a filing must still be new, consented and from the country of the filing.
4. **GE's open platform is a door**, not only a threat: it is a stated way for an outside vendor's
   application to run on GE machines.

## 2. Handheld and point-of-care makers

Table 2. AI of the handheld and point-of-care ultrasound makers (US data from note 04).

| Maker | AI cleared in the United States | Abdominal function | Price anchor |
|---|---|---|---|
| Butterfly Network (US) | Bladder volume tool (2020), gestational age tool (2026-03-27); marketplace with 30 partner applications, 4 of them cleared (first quarter of 2026) [P], [S] | None found for liver, kidney or gallbladder | Probe $3,899; membership from $299 per year, which includes the AI tools [S] ([Butterfly pricing](https://www.butterflynetwork.com/pricing)) |
| Clarius (Canada) | Tendon, bladder, pregnancy, prostate, nerve and heart function tools, 2023 to 2026 [P] | None found | Membership $595 per year [S] ([Clarius](https://store.clarius.com/pages/membership-information)) |
| Exo (US) | Bladder, lung, heart strain, a platform; "14 cleared AI indicators" by its own count [P], [S] | **Live quality score for abdominal views** (upper quadrants and pelvic), cleared 2026-02-24 (K260217); tested on 184 patients and 200 clips, agreement with sonographers 0.94 to 0.95 [P] | Not found |
| EchoNous (US) | **AI FAST**: labels structures and names the view in heart, lung and **abdominal** scans (K233826, 2024-08-29) [S] ([summary mirror](https://fda.innolitics.com/device/K233826)) | Yes, structure labels | Not found |
| GE HealthCare (Vscan, Venue) | Heart guidance (Caption), lung guidance, bladder volume [P] | Bladder | Not found |
| Mindray (TE Air) | Cleared 2025-05-30; AI content not stated in the summary [P] | Not found | Not found |

**Reading.** On handhelds, AI is bundled into a yearly membership of $299 to $695. No handheld maker
was found with tools for liver, kidney or gallbladder findings; one has abdominal structure labels
and one scores the quality of abdominal views.
Handheld users are the least trained, so the need for help is highest there. A partner application
on a handheld platform can therefore expect a share of a few hundred dollars per device and year,
not more.

## 3. Dedicated liver devices

From the regulator's database (detail in note 04, Table 7): Echosens FibroScan (France, 10
clearances 2015 to 2023), Sonic Incytes Velacur (Canada, 5 clearances to 2025-06-26, with a
machine-learning overlay that shows the liver), E-Scopics Hepatoscope (France, 4 clearances to
2026-06-09), Eieling Technology (China, 3 clearances 2024 to 2026: two portable stiffness devices
and a liver fat system). Oncoustics (Canada) has no US clearance as of 2026-11-23 [P].

**Reading.** "Measure liver fat and stiffness" is taken by devices built for it, validated against
MRI. A low-cost Chinese maker has entered. Competing on that claim with a visual grade would fail.

## 4. Research that is close to product

- **Live detection of liver lesions in video**: a multicentre study in npj Digital Medicine (April
  2026); it detects but does not classify, and names no approval [S]
  ([paper](https://www.nature.com/articles/s41746-026-02629-y)). No approved product of this kind
  was found for Korea, Japan or China; their regulator databases were not searched.
- **Risk and early detection of liver cancer on ultrasound** in patients with advanced liver
  disease (STARHE models, JHEP Reports 2025) [S]
  ([PMC12448012](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12448012/)).
- **Guidance for novices in the abdomen**: a study with 30 non-sonographers found acceptable-quality
  trauma scans in 84% with AI guidance against 68% without (a 2023 quality-improvement study; I
  could not match it to one link with certainty); a prototype guided novices to
  kidney and bladder views (WFUMB Ultrasound Open, December 2024); ten nurses with guidance took
  aorta images judged comparable to physicians' (npj Digital Medicine 2024) [S].
- **Quality standards are forming**: a hospital medicine society published minimum image quality
  criteria for five point-of-care uses, the abdomen among them
  ([PMC12865264](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12865264/)); a 2026 research system
  rates abdominal standard views with a vision-language model
  ([arXiv 2603.25886](https://arxiv.org/abs/2603.25886)) [S]. A scan check should follow such
  criteria instead of inventing its own.
- **Open foundation models**: EchoCare with 4.5 million open ultrasound images [P]
  ([arXiv 2509.11752](https://arxiv.org/abs/2509.11752)).
- **A peer from the region**: a Vietnamese company obtained US clearance in December 2024 for liver
  outlining on CT, tested on 450 scans of 150 patients (K241543) [P]. It shows the size of test set
  a small Asian vendor needed for an outlining tool.

## 5. What is open

Table 3. Where an outside vendor still has room in abdominal ultrasound AI (my reading of Sections
1 to 4; every row is [A] built on the evidence named).

| Opening | Why it is open | What stands against it |
|---|---|---|
| **Abdominal assistant for makers that lack one** (mid-size and handheld makers) | Only a few makers show such functions; no software dedicated to liver, kidney or gallbladder is on the US list; makers below the top three have few AI clearances there | The feature is turning into standard equipment, so the price per unit is low |
| **Software that works on images from any maker**, old machines included | Large makers tie AI to their newest machines | Needs its own approval; image quality of old machines |
| **Scan-quality and completeness check for training and audit** | One handheld maker scores abdominal view quality live on its own device (Exo). No product was found that checks a full abdominal protocol on any maker's images, or that serves training and audit. The US emergency physicians' college wrote in May 2025 that no commercial product does broad quality review [S] ([article](https://www.acep.org/emultrasound/newsroom/may-2025/ai-in-pocus-quality-assurance-the-pros-and-cons)) | Small market; a live score during patient scans is treated as a medical device in the United States [P]; must not drift into diagnosis claims |
| **Guidance for non-experts in the abdomen** as a cleared claim | Guidance is cleared for heart, leg veins and lung only (note 04, Section 5) | Needs a user study with patients; GE has shown it can extend guidance to new areas quickly |
| **Flags for kidney and gallbladder findings** (blocked kidney, stones) | No cleared product found | Needs reader studies; uncertain willingness to pay |
| **Liver package for health checks** (fat grade with the supporting signs, cirrhosis signs, route to a stiffness test) | Health-check volume in East and Southeast Asia; drugs raise demand for finding patients | Fat tools of the large makers; no outside reference in the team's data yet |
| **Lesion help in liver cancer screening** | Ultrasound misses about half of early cancers; Asia has 70% of cases | Samsung already ships a live aid; needs video and outcome data the team does not have |

## 6. Limits

- Functions of the large makers were found through one or two summaries per maker and through
  company pages. A function I did not find may exist. Chinese-language, Japanese-language and
  Korean-language sources were not searched, and approvals outside the United States were not
  checked.
- Clearance status of the Samsung liver functions and of the Siemens abdomen function in each
  country is not established.
- No price of any large maker's AI option was found.
