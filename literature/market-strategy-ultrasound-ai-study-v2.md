# Market and strategy study, version 2: ultrasound AI and radiology AI, and a staged plan from dataset to sales

- Date: 2026-12-02 (data pulled on 2026-12-01 and 2026-12-02). Written by Claude (Fable 5.2) at the
  user's request, in the role of market and business strategist of the team (an AI vendor that has
  invested in an ultrasound dataset and has computer-vision experience).
- This version replaces [version 1](market-strategy-ultrasound-ai-study.md) of 2026-12-01. Version 1
  rested mostly on summaries of web searches. Version 2 rests on data I pulled and counted myself
  (the US regulator's device list and database, 27 clearance summaries, World Bank data, regulator
  texts), on two models with stated assumptions, and on 45 further searches. Section 2 lists
  what changed, including two corrections.
- **Nothing is decided here.** Section 13 asks three questions, each with a default.
- Evidence and detail are in eight notes:
  [01 own dataset](market-strategy-ultrasound-ai-notes/01-own-dataset-position.md),
  [02 market, players, features (version 1)](market-strategy-ultrasound-ai-notes/02-market-players-features.md),
  [03 regions (version 1)](market-strategy-ultrasound-ai-notes/03-regions-regulation-payment.md),
  [04 US clearance census](market-strategy-ultrasound-ai-notes/04-us-clearance-census.md),
  [05 country data and ranking](market-strategy-ultrasound-ai-notes/05-country-data-and-ranking.md),
  [06 competitors in abdominal and liver ultrasound AI](market-strategy-ultrasound-ai-notes/06-competitors-abdominal-liver.md),
  [07 money: payment, prices, deals, models](market-strategy-ultrasound-ai-notes/07-money-payment-prices-deals-models.md),
  [08 approvals, reliance, data law, base country](market-strategy-ultrasound-ai-notes/08-approvals-reliance-data-law.md).
  Figures, their script and inputs: [figures folder](market-strategy-ultrasound-ai-figures/).
  Downloaded documents: [index](market-strategy-ultrasound-ai-papers/README.md).

**Evidence marks** (labels of this study only): **[P]** primary data or document read and counted
by me; **[S]** web-search summary of the linked page, page not opened by me, a lead to verify;
**[A]** my assumption or estimate; **[M]** from memory, unverified.

**Terms.** A "maker" is a company that builds ultrasound machines. A "clearance" is the US
regulator's permission to sell a device, here mostly by the 510(k) route (for a device similar to
one already sold, its "predicate"). "Reliance" means one country's regulator shortens its review
because another has approved the same device. "Point-of-care ultrasound" is a handheld or portable
scanner used by the treating clinician. Three product names are used throughout:

- **the scan check**: software that scores whether an abdominal scan shows each organ well enough
  and is complete; for training and audit, not for diagnosis;
- **the assistant**: organ recognition, labels, scan-quality hints and later liver, kidney and
  gallbladder findings, built into a maker's machine and registered by that maker;
- **the own product**: the same functions as stand-alone software that reads images from any
  maker's machine, under the team's own registration.

## 1. The answer on one page

**Recommendation.** Sell in this order: (1) the scan check to health-check chains, training
programmes and makers' education teams; (2) the assistant inside the machines of one or two
mid-size or handheld makers; (3) the own product, registered first in Singapore, then cleared in
the United States. Write every contract so that it returns de-identified video exams. Do not lead
with liver fat measurement and do not make dataset licensing the business.

**Six findings that carry it.**

1. **Ultrasound AI is growing, and almost no outside vendor works on the abdomen.** On the US regulator's
   list, ultrasound AI clearances rose from 29 (2023) to 54 (2025). Of 76 clearances of ultrasound
   AI software, 47 are for the heart and **none is dedicated to liver, kidney or gallbladder**; one
   handheld maker's platform scores the quality of abdominal views [P].
2. **But the large makers already do abdominal AI inside their own machines.** GE HealthCare ships
   organ recognition and automatic abdominal measurements; Samsung ships live marking of possible
   liver lesions and an AI fat tool [P], [S]. So the opening is for makers that lack these
   functions, for old and handheld machines, and for checks that work on any maker's images.
3. **The evidence bar for the first step is low.** GE's abdominal organ recognition was cleared on
   a test with 49 people and 1,186 images [P]. Guidance products for non-experts were cleared with
   63 to about 600 patients [P]. The team's models can be trained on what it has; the test data
   must be collected new.
4. **Nobody pays extra for abdominal ultrasound AI.** No insurer payment exists for it anywhere I
   looked; handheld makers bundle all their AI into memberships of $299 to $595 a year [S]. Revenue
   will come from makers' and providers' budgets and stay small per unit.
5. **The realistic prize is a sale of the company or a small profitable firm, not a large
   independent one.** The best public case, an AI supplier inside GE's pregnancy machines, earned
   about £2.0 million a year and was bought by GE for £40.5 million [S]. All six ultrasound AI firms
   bought since 2022 held at least two US clearances before the deal [P].
6. **Geography should be split: learn in one group of countries, earn in another.** Scored on data
   and rules, India, Egypt, Thailand, Indonesia and Vietnam are the best places to build data and
   evidence; Japan, the United States and Singapore are the best places to earn; **Thailand and
   Vietnam are the only countries above average on both** (Section 6).

**What it costs and what it could return** (beyond the present team's salaries; my estimates [A]):

| Investment level | Extra cost | What it buys | Revenue in year 3 if it works |
|---|---|---|---|
| Lean, 24 months | $80,000 to $200,000 | Scan check on sale; one maker pilot; 1,000 new video exams; no own approval | toward the low case, about $0.2 million a year |
| Medium, 24 months | $0.7 to $1.4 million | Adds a quality system, Singapore registration, a patient study, 3,000 exams with outside reference | toward the base case, about $2.3 million a year |
| High, 36 months | $5 to $10 million | Adds US clearance, EU certificate, sales teams in two regions | between base and high case ($17.3 million, unlikely) |

**First three actions** (all inside the lean level):

1. Fill a rights register for the 20 largest datasources; they hold 73.2% of the images. The
   dataset holds no record of consent or licence, so today no option is safe to sell.
2. Talk to 15 to 20 buyers before building: mid-size and handheld makers, health-check chains in
   Thailand, Vietnam and Japan, and GE's partner programme.
3. Test the team's models against an open foundation model on the team's own test set. If the open
   model matches them, the value is in labels, evidence and channel, and the plan holds; if the
   team's models are clearly better, that is a selling point.

## 2. What changed since version 1

Table 1. Changes from version 1 of this study (2026-12-01) to version 2, with the reason.

| Topic | Version 1 said | Version 2 says | Kind |
|---|---|---|---|
| Saudi Arabia | Accepts approvals of six regulators to shorten its review | Its short route **excludes approvals based on a predicate, which is what a US 510(k) is**, and may exclude software and AI devices [P] | **Correction** |
| Liver and abdominal AI of large makers | Liver cancer screening AI is "research only"; abdomen is less crowded | GE and Samsung already ship abdominal and liver AI in their machines; the opening is narrower (note 06) | **Correction** |
| EU AI Act | Delay to 2028 is a provisional agreement | It is law: Regulation (EU) 2026/1744, in force 27 July 2026; duties for AI in devices from 2 August 2028 [S] | Update |
| First product | The assistant through makers | The scan check first, because it needs the least evidence and brings video data in | Change of plan |
| Singapore | Default base, reason not shown | Fees about S$4,500 to S$6,800; its registration is accepted by Malaysia, Thailand and Australia, but not by Vietnam's quick route, Brazil or the Gulf [S] | Refined |
| US clearance | A late step for US sales | Also the asset buyers pay for: 6 of 6 acquired firms had at least two [P] | New finding |
| Cost of the medium and high levels | $1 to $3 million; $8 to $20 million | $0.7 to $1.4 million; $5 to $10 million, with line items (note 07) | Refined |
| Velacur ONE (a liver device) | Cleared August 2025 | Decision dated 2025-06-26; August was the announcement [P] | Minor |
| Evidence base | Mostly search summaries | Regulator data counted by me; 27 clearance summaries read | Method |

## 3. What the team has

Detail: [note 01](market-strategy-ultrasound-ai-notes/01-own-dataset-position.md).

- Dataset version 261023: 29,468 images from 72 datasources, 260 labels. Strongest: liver outline
  on 18,028 crops, kidney on 11,352, fat grades on about 16,500, about 30 liver signs, thousands of
  images marked free of a named disease, and about 20 image-quality labels.
- **No record of rights.** The task-crop table has no field for origin, consent or licence. By
  folder layout, at least 13 datasources with 5,172 images (17.6%) look like public downloads.
- **Still images, readers' judgement, no outside reference** (no MRI fat fraction, no pathology).
- For scale: an open ultrasound set of 4.5 million images exists [P]. The team's advantage is the
  label layer and a working labelling process (38 projects), not volume.

What this allows: training of organ recognition, quality scoring and a first fat-grade model. What
it does not allow: any claim to a regulator or a buyer without new, consented test data.

## 4. The market in facts

![Ultrasound AI clearances per year, systems and software](market-strategy-ultrasound-ai-figures/fig1-ultrasound-ai-clearances-by-year.svg)

Figure 1. Ultrasound AI entries on the US regulator's list of AI-enabled devices by decision year,
split into ultrasound systems with AI functions and ultrasound AI software (n = 213 for 2018 to
29 June 2026; my count from the list fetched 2026-12-01; note 04).

- The list holds 1,614 AI-enabled devices; radiology leads 1,230 (76.2%); at least 217 (13.4%) are
  ultrasound [P].
- Three makers hold 83 of the 141 ultrasound system entries (59%): GE HealthCare 40, Philips 25,
  Samsung Medison 18 [P].

![Ultrasound AI software by body area](market-strategy-ultrasound-ai-figures/fig2-ultrasound-ai-software-by-body-area.svg)

Figure 2. Stand-alone and add-on ultrasound AI software cleared in the United States, by body area
(n = 76 clearances of 29 applicants, to June 2026; no software is dedicated to liver, kidney or
gallbladder, and one platform entry scores the quality of abdominal views; note 04).

- Market size estimates for AI in ultrasound in 2025 run from $1.0 to $2.6 billion and include AI
  sold inside machines [S] (version 1, note 02). Unit data is poor: one report gives 48,000
  handhelds and over 120,000 ultrasound machines shipped a year [S, weak].
- Funding is selective: the average ultrasound AI round was about $15 million in 2025 (about $6
  million in 2024), analysts report more vendors looking for a buyer as their money runs out, and
  one tracker reports disclosed imaging AI funding down 31% in 2026 [S].

## 5. Competitors and the opening

Detail: [note 06](market-strategy-ultrasound-ai-notes/06-competitors-abdominal-liver.md).

Table 2. Who covers which abdominal AI function today, and where the team could enter (my reading
of note 06; "open" means no product was found, not that none exists).

| Function | Large makers | Handheld makers | Dedicated liver devices | Open for the team? |
|---|---|---|---|---|
| Organ recognition and labels | GE, Siemens (shown) | EchoNous | no | For makers without it, and for any-maker software |
| Automatic measurements | GE (kidney, aorta, bile duct) | bladder only | no | Low value alone |
| Scan-quality and completeness check | not found | Exo: live quality score for two groups of abdominal views, on its own handheld [P] | no | **Yes, first product**: a check of the full protocol on any maker's images, for training and audit |
| Guidance for non-experts, as a cleared claim | GE for heart and lung | heart and leg veins, by software firms whose products run on handhelds | no | Yes; no abdominal clearance exists [P] |
| Liver fat | GE, Samsung, Siemens | no | four makers, one low-cost Chinese | **No**, except as a grade with signs on machines that lack a tool |
| Liver lesion marking | Samsung | no | no | Later, with video and outcome data |
| Kidney and gallbladder finding flags | not found | not found | no | Yes, second step |

Two facts shape the entry:

- **GE opened its general imaging machines to third-party applications in February 2026** [S]. A
  breast tool and a thyroid suite from outside firms already run there. This is a channel as well
  as a competitor.
- **Mid-size and Chinese makers show few AI clearances** on the US list (Mindray 1 entry against
  18 US ultrasound clearances in 2024 to 2026) [P]. They are the natural first partners.

## 6. Where to earn and where to learn

Detail and all scores: [note 05](market-strategy-ultrasound-ai-notes/05-country-data-and-ranking.md).

![Scatter of 20 countries by learn score and earn score](market-strategy-ultrasound-ai-figures/fig4-countries-earn-and-learn.svg)

Figure 3. Earn score against learn score for 20 countries (scores 1 to 5 from World Bank data,
disease burden and rule-based judgement; circle area follows population; grey lines mark the mean
of the 20; note 05, Table 2).

- **Need.** Liver cancer: 843,045 new cases a year, 70.2% in Asia [P]. Rates per 100,000: Egypt
  32.0, Thailand 22.7, Vietnam 20.2, China 15.0, South Korea 13.7, Japan 9.2, United States 6.8
  [P]. Ultrasound, the standard check for people at risk, finds only 47% of early cancers [S].
  Fatty liver affects about 30% of adults worldwide [S].
- **Ability to pay.** Health spending per person: United States $13,473; Japan $3,638; Singapore
  $3,922; Saudi Arabia $1,825; China $763; Thailand $327; Vietnam $197; India $85 [P].
- **Result.** Earn: Japan, United States, Singapore (in the top five in 98% to 100% of 4,000
  random re-weightings). Learn: India, Egypt, Thailand, Indonesia (98% to 100%). Thailand and
  Vietnam are above average on both.

How to use it:

1. **First customers and first data partners in Thailand and Vietnam**: private hospital and
   health-check chains; Vietnamese employers must pay for a yearly health check [S].
2. **Evidence studies in India or Southeast Asia**, where a patient exam costs a fraction of a US
   one [A], with one site in the country of each filing.
3. **Japan as the first high-price market**, through a local partner: abdominal ultrasound is part
   of the yearly health check (about 3.7 million full checks a year) and hospitals can earn an
   add-on fee for listed AI [S].
4. **China only as a supplier to its makers' export models**: no extra charge for AI is allowed
   there, and data must stay [S].

## 7. Approvals: the order and the clocks

Detail: [note 04](market-strategy-ultrasound-ai-notes/04-us-clearance-census.md) and
[note 08](market-strategy-ultrasound-ai-notes/08-approvals-reliance-data-law.md).

![Order of approvals and what each opens](market-strategy-ultrasound-ai-figures/fig7-approval-sequence.svg)

Figure 4. The order of approvals proposed in this study and the markets each one opens (reliance
routes as found in December 2026; note 08, Table 1).

Table 3. The four approval steps compared (fees and times from the sources of note 08 and note 04).

| Step | Official fees | Time of the review | Evidence, from comparable cleared products | Opens |
|---|---|---|---|---|
| 1. Inside a maker's file | paid by the maker | the maker's | 49 people, 1,186 images for GE's organ recognition [P] | Wherever the maker sells |
| 2. Singapore, own registration | about S$4,500 to S$6,800 [S] | not found for the full route; 100 to 160 working days on the shorter route [S] | to be agreed with the regulator | Singapore; Malaysia, Thailand, Australia by reliance [S] |
| 3. United States, 510(k) | $7,163 for a small business, plus $13,785 a year [P] | median 119 days, 90% within 245 (n = 117) [P] | guidance: 63 to 594 patients, 2 to 5 sites, 8 to 14 users; detection aid: 6 readers, 748 cases [P] | United States; Brazil, Vietnam, planned United Kingdom by reliance [S]; **not** Saudi Arabia's short route [P] |
| 4. EU certificate | average €313,183 notified body fees [P] | average about 20 months [P] | not researched | EU; accepted by Saudi Arabia, Malaysia, Australia, Vietnam [P], [S] |

![Days from receipt to decision for US clearances](market-strategy-ultrasound-ai-figures/fig3-us-review-days.svg)

Figure 5. Days from receipt to decision for 510(k) clearances on the US list of AI-enabled devices
decided in 2024 to 2026, by group (thick bar: 25th to 75th percentile; thin line: to the 90th;
ring: median; note 04, Table 5).

Three facts that make the US step lighter than its reputation:

- **The device type exists.** Scan guidance by AI was cleared for the heart in 2020 and extended in
  2026 to leg veins and to the lung, each time with the heart device as predicate [P]. An abdominal
  guidance product would follow the same route.
- **Later model updates can be approved in advance.** One guidance device was cleared in 2025
  together with its plan for later changes [P]. This is what lets a growing dataset improve a
  cleared product without a new filing each time.
- **Small foreign firms pass.** Examples in the data: firms from Vietnam, Lithuania, Turkey and
  Dubai; the Dubai firm's review took 117 days [P].

**One trade-off to decide at month 18.** If the aim is to sell products in Asia, the US step can
wait. If the aim is to sell the company within three to four years, pull the US step forward: it
is what all six buyers bought (Section 9). A meeting with the US regulator before filing costs no
fee [M] and can be held at about month 12 in either case.

## 8. Product plan: claims in the order of the evidence they need

Table 4. The product steps, what each claims, and the evidence it needs (evidence sizes from the
cleared products in note 04, Table 6; months as in Section 10).

| Step | What it claims | Is it a medical device? | Evidence needed | Uses which data |
|---|---|---|---|---|
| A. Scan check (months 3 to 12) | "This scan shows liver, kidneys, gallbladder well enough, or not; these views are missing" | A live score during patient scans is a device in the United States (one cleared precedent) [P]; a review tool for training and audit may not be; needs a regulatory opinion [A] | Agreement with expert graders; the cleared precedent used 184 patients and 200 clips [P] | Present organ and quality labels |
| B. Assistant in a maker's machine (months 4 to 18) | Organ labels, quality hints, automatic steps | Yes, as part of the maker's machine | About 50 people per the GE precedent [P] | Present labels plus the maker's own images |
| C. Own product, Singapore (months 12 to 24) | The same on any maker's images | Yes | Patient study, size to agree with the regulator; plan for 240 to 594 patients, the range of the US guidance studies [P] | New video exams from partner sites |
| D. Guidance for non-experts, United States (months 20 to 34) | "A nurse or general doctor can take usable abdominal views with it" | Yes, existing device type | 8 to 14 users, 63 to 594 patients, 2 to 5 sites [P] | New video exams, some from a US site |
| E. Liver and finding layers (months 18 to 36) | Fat grade with its supporting signs; signs of cirrhosis; possible blocked kidney, stones | Yes | Comparison with MRI fat fraction or a stiffness test; a reader study of about 750 cases for finding flags [P] | New exams with outside reference |

Why liver fat is not first: three large makers and four device makers already sell fat tools tied
to an outside reference [P], [S]. A visual grade cannot compete on that claim. It still has a place
in step E on machines without a tool, shown with the signs that support it, and sending patients
on to a stiffness test. An image-only method does not find liver scarring reliably (AUROC 0.67 in
one 2026 preprint against 0.78 for stiffness methods) [S], and the new liver drugs are for patients
with scarring.

## 9. Money

Detail: [note 07](market-strategy-ultrasound-ai-notes/07-money-payment-prices-deals-models.md).

**Who pays.** No separate payment for abdominal ultrasound AI was found in any country. The two
ultrasound AI products with their own US payment proved a disease-specific result (heart failure
detection, $299.91 per outpatient use) or a new kind of care (nurses taking heart scans) [S].

![Revenue ranges by sales channel in year 3](market-strategy-ultrasound-ai-figures/fig5-revenue-ranges-by-channel.svg)

Figure 6. Revenue range per sales channel in the third year after the first contract (bar: low to
high case; ring: base case; log scale; every input is an assumption listed in note 07, Table 4).

- **Base case: about $2.3 million a year in year 3** across four channels (makers $0.63 million,
  chains $0.9 million, scan check and training $0.32 million, services to drug companies and
  researchers $0.45 million). Low case $0.2 million; high case $17.3 million [A].
- **Largest lever: exams read for chains.** Moving that one input from its low to its high value
  moves the total from $1.5 to $5.0 million; the royalty per machine matters less.
- **Reality check.** A UK firm's AI inside GE's pregnancy machines earned about £2.0 million in
  2023 after several years [S]. The base case assumes the team reaches a similar level with
  smaller partners and four channels. That is ambitious, not conservative.

Table 5. What buyers paid for in six ultrasound AI acquisitions (prices [S]; clearance counts [P]).

| Bought firm | Buyer, year | Price | US clearances before the deal |
|---|---|---|---:|
| Medo.ai | Exo, 2022 | not disclosed | 2 |
| Caption Health | GE HealthCare, 2023 | not disclosed (had raised about $70 million) | 6 |
| DiA Imaging Analysis | Philips, 2023 | not disclosed | at least 4 |
| Intelligent Ultrasound, clinical AI | GE HealthCare, 2024 | £40.5 million, about 20 times its yearly AI revenue | 2 |
| Sonio | Samsung Medison, 2024 | about $92.7 million | 2 |
| See-Mode | RadNet, 2025 | not disclosed | 2 |

**What "through to sale" can mean, and what each needs:**

| Meaning | Needs | Realistic with |
|---|---|---|
| First product sales | Clean rights, the scan check, one chain or maker | Lean level |
| A small firm that pays for itself | Base-case revenue in all four channels, low-cost base | Medium level |
| Sale of the company to a maker | At least one US clearance, a function running in a maker's machine, a consented dataset with video and outside reference | Medium level plus the US step, or high level |

## 10. The staged plan

![Timeline of work streams and gates for the medium investment level](market-strategy-ultrasound-ai-figures/fig6-plan-timeline.svg)

Figure 7. Work streams and decision gates of the plan at the medium investment level, months 0 to
36 (bars are planned durations and assumptions; regulator review times inside them follow note 04
and note 08).

Table 6. Stages, the gate that ends each, and the stop rule.

| Stage | Months | Work | Gate: all must be true | If the gate fails |
|---|---|---|---|---|
| 0. Foundations | 0 to 4 | Rights register for the 20 largest datasources; 15 to 20 buyer talks; test against an open foundation model; choose base country and adviser | Rights-clean subset known; 3 buyers ready to test; test result in hand | If under half of the data is clean: start with newly collected data only |
| 1. First sales and data contracts | 3 to 9 | Scan check on sale; pilot of the assistant with one maker; first two partner sites collect video exams | **Gate 1, month 9**: one signed contract with a data-return clause; 1,000 new consented video exams; first revenue | No maker pilot by month 9: drop the maker channel as lead, keep scan check and services |
| 2. First approvals | 9 to 18 | Quality system; assistant released in a maker's machine; study and filing in Singapore; reference data at sites | **Gate 2, month 18**: function in the field in one maker's machine; Singapore filing accepted for review; 5,000 exams, 500 with outside reference; decision on the US step | No filing possible: stay a supplier to makers and a services firm |
| 3. Anchor and expansion | 18 to 36 | Reliance filings in Malaysia, Thailand, Australia; US study and 510(k); liver and finding layers; first drug-company contract | **Gate 3, month 36**: US clearance; repeat revenue covers the regulatory team; 25,000 exams, 2,500 with reference | Decide between sale of the company and a smaller services firm |
| 4. Scale or sale | 36 on | Own sales in two regions, or sale to a maker | Owners' decision | |

**The data-growing position, in numbers.** The targets above are small on purpose. The training
sets named in US files of comparable cleared products were 520 exams, 1,036 patients and 1,483
patients [P]. A consented set of 5,000 abdominal video exams from six or more sites, three
countries and six or more makers' machines, 500 of them with an outside reference, would exceed
those by month 18. Volume is not the aim; four properties are: consent for product use, video,
variety of machines and sites, and an outside reference for a share of cases.

How the data keeps growing after that [A]:

1. Every contract trades price for data: a lower fee for a partner that returns de-identified
   exams, the model's output and the user's correction.
2. Where images may not leave a country (Vietnam needs a filed assessment; China in practice keeps
   data inside [S]), training runs in the country and only the model leaves.
3. The team's labelling process labels only the cases the model is unsure about.
4. The plan for later model changes, cleared with the product [P], lets new data improve the
   product without a new filing each time.

## 11. Scenarios

Table 7. Investment levels (extra cost beyond the present team; line items in note 07, Table 5).

| Level | Extra cost | Stages reached | Own approvals | Outcome that is realistic |
|---|---|---|---|---|
| Lean, 24 months | $80,000 to $200,000 | 0 and 1 | none; rides on a maker's file | First sales, growing consented dataset, a fundable case |
| Medium, 24 months | $0.7 to $1.4 million | 0 to 2, start of 3 | Singapore, then reliance | Self-supporting small firm in a low-cost base, or a candidate for sale after the US step |
| High, 36 months | $5 to $10 million | 0 to 3 | Singapore, United States, EU | Clearances, multi-region sales, credible sale to a maker |

Table 8. Base country options (facts in note 08, Table 3; company law and tax not researched).

| If the team can incorporate in | Then | Because |
|---|---|---|
| Singapore | Use it as the legal maker for Asia (default) | Low fees, respected regulator, accepted by Malaysia, Thailand, Australia; grants capped at S$400,000 and S$800,000 [S] |
| United States | Add a US entity when a US investor or the US filing comes | US research grants need majority US ownership [S]; buyers value US clearances [P] |
| An EU country | Only with a leading European hospital partner | Certificate takes about 20 months [P]; the EU accelerator pays up to €2.5 million but about 3% of applicants succeed [S] |
| The Gulf | Sales office later | The short approval route does not take a 510(k) and may exclude AI software [P] |
| India, Thailand or Vietnam only | Keep development and data work there; register products through a maker or a Singapore entity | Best places to learn; weaker as a base for approvals others accept |
| Only the present country | Lean level: sell through makers' files and non-device tools | An own registration travels only if it comes from a regulator that others accept (note 08, Table 1) |

## 12. Risks and what would change the plan

| Risk | Sign to watch | Response |
|---|---|---|
| Rights are weak | Register shows under half of the images clean | Train on clean data only; collect new data first |
| Makers bundle abdominal AI at no charge | Mid-size makers announce their own tools | Lead with the scan check and the any-maker product; sell data-return terms, not features |
| Open foundation models match the team's models | Stage 0 test | Value moves to evidence, approvals, channel; plan holds, pricing drops |
| A partner keeps the data | Contract talks stall on the data clause | No integration work before the clause is signed |
| The scan check is ruled a medical device | Adviser's opinion | Sell it for training only until step C |
| Chains will not pay per exam | Pilots end without renewal | Per-site yearly licence; move effort to makers and services |
| Rules move | UK reliance from 2027, India data rules from May 2027, US guidance on AI device life cycle still a draft | Re-check before each filing |

## 13. Questions for the user (each has a default; "ok" accepts all three)

1. **Who fills the rights register for the 20 largest datasources of dataset version 261023?**
   Default: I prepare the register as a new table in that dataset's `derived/` folder, pre-filled
   with counts, and you name the person. Alternative: you tell me the origins and I fill it; wins
   if you know them yourself. Cost to reverse: none. This question is open since version 1.
2. **Do you accept the changed order: the scan check first, the assistant second, the own product
   third?** Default: yes, because the scan check needs the least evidence (the one cleared precedent
   used 184 patients), has one narrow competitor tied to a single maker's handheld, and brings
   video data in. Alternative: the assistant first; wins if a maker is already willing to
   integrate. Cost to reverse: low before month 9.
3. **Should the plan go into the project's records now?** Default: not yet; first the buyer talks
   and the rights register, then a `/consult` session turns Sections 10 and 13 into a discussion
   record, proposed decisions and board tasks. Alternative: record it now; wins if others on the
   team must start work on it this month. Cost to reverse: low.

## 14. Limits

- The census covers the United States only and ends in June 2026 for the list (November 2026 for
  the database). The list is incomplete by the regulator's own statement. Ultrasound software was
  found by name; counts are "at least".
- Functions of large makers were found through a few summaries and company pages. Approvals in the
  EU, Japan, South Korea and China were not checked. Sources in Chinese, Japanese and Korean were
  searched once or not at all.
- The country ranking mixes data with rule-based judgement; the revenue and cash models are built
  from assumptions. They order options and show orders of size. They do not predict.
- Reliance routes come from law-firm and consultancy summaries, except Saudi Arabia's. Whether a
  route accepts AI software in practice was checked only there.
- Not researched: company law and tax, patents, prices of makers' AI options, royalty rates in
  real contracts, device class of each product step in each country.
- No paid market report was bought. Ten public sources refused automated download in version 1,
  and the site of Singapore's regulator in version 2; the document index lists them.
- The team's country, contacts and capital are unknown to me. One strong hospital or maker contact
  changes the best first country more than any score here.
