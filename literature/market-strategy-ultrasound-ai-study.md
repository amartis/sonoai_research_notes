# Market and strategy study: ultrasound AI and radiology AI, and a staged plan from dataset to sales

> **Replaced on 2026-12-02 by [version 2](market-strategy-ultrasound-ai-study-v2.md)**, which rests on
> primary data and corrects two statements of this version: on Saudi Arabia's reliance route and on
> the abdominal AI of the large machine makers. This version is kept unchanged below as the record
> of 2026-12-01.

- Date: 2026-12-01. Written by Claude (Fable 5.2) at the user's request, in the role of market and
  business strategist of the team (an AI vendor that has invested in an ultrasound dataset and has
  computer-vision experience).
- Question: how can the team reach a position where its data keeps growing, and get from the
  dataset to sales? Covered: the market for ultrasound AI and other radiology AI, feature trends,
  major players, barriers by region (regulation, payment, purchasing power), options, and a staged
  plan under several scenarios (investment level, country of incorporation).
- How: 41 web searches on 2026-12-01, plus 16 public documents downloaded and text-checked
  (index: [market-strategy-ultrasound-ai-papers/README.md](market-strategy-ultrasound-ai-papers/README.md)).
  Own data: only the committed aggregate records of dataset version 261023
  ([labels-261023.md](../../docs/labels-261023.md), [datasets/261023/README.md](../datasets/261023/README.md)).
  One table was read later the same day with the user's ok (`taskcrops_df`, aggregates only;
  note 01, Section 5). No image was opened.
- **Status.** The user accepted the three defaults of Section 11 on 2026-12-01. No decision record
  exists yet; the study still only proposes.
- Detail and sources are in three notes:
  [01 own dataset position](market-strategy-ultrasound-ai-notes/01-own-dataset-position.md),
  [02 market, players, features](market-strategy-ultrasound-ai-notes/02-market-players-features.md),
  [03 regions: regulation and payment](market-strategy-ultrasound-ai-notes/03-regions-regulation-payment.md).

**Evidence marks used in every table and claim** (labels of this study only):

- **[P]** primary document, downloaded and its text read by me on 2026-12-01.
- **[S]** web-search summary of the linked page; I did not open the page itself. Treat as a lead
  to verify before it carries a decision.
- **[A]** my own assumption or estimate. Not a fact.
- **[M]** from memory, unverified.

Abbreviations: OEM = a maker of ultrasound machines; SaMD = software as a medical device (software
that is itself the regulated product); POCUS = point-of-care ultrasound (a handheld or portable
scanner used by the treating clinician); QMS = quality management system (ISO 13485); FDA 510(k) =
the US clearance route for a device similar to one already on the market; CE/MDR = the European
Union's conformity mark under the Medical Device Regulation; MASLD = metabolic dysfunction-associated
steatotic liver disease (fatty liver); MRI-PDFF = liver fat fraction measured by MRI, the usual
reference for fat quantification.

## 1. Summary

1. **The market is real but hard for a small AI-only vendor.** Radiology holds about 76% of the
   1,524 AI devices on the US regulator's list (March 2026) [S], yet only two payment codes of the
   main US kind (CPT Category I) cover imaging AI, both for heart CT [S]. In China, AI assistance
   in imaging (ultrasound included) is priced the same as the exam with no extra charge [S]. So AI
   is mostly paid for by the provider or bundled into the machine, not by an insurer.
2. **Ultrasound AI is being absorbed by the machine makers.** GE HealthCare bought Caption Health
   (2023) and the clinical AI of Intelligent Ultrasound (about $51M, 2024); Samsung Medison bought
   Sonio (about $92.7M, 2024); Philips bought DiA (2023); RadNet bought See-Mode (2025) [S].
   Analysts expect AI to become a standard feature of the machine, which pushes prices of single
   features toward zero [S].
3. **The team's dataset is deep, not large.** 29,468 images, 72 datasources, 260 labels. An open
   ultrasound set of 4.5 million images now exists (EchoCareData) [P]. The asset is the labelling
   depth in the upper abdomen: liver outline on 18,028 crops, steatosis grades on about 16,500
   crops, kidney on 11,352 crops, plus about 30 liver signs. It is not a scale advantage.
4. **Recommendation.** Build one product family, an **abdominal ultrasound assistant** (organ
   recognition and scan-quality check; liver fat grade from the plain image; flags for kidney and
   gallbladder findings), and sell it first **through device makers and health-check or clinic
   chains in Asia**, under contracts that return de-identified scans and outcomes. Do not make
   dataset licensing or a liver-fat-only product the main business. Reasons are in Section 7.
5. **Use the regional differences in this order:** collect data and evidence where volumes are
   high and costs low; take the first regulated approval in a country whose approval others accept;
   sell at higher prices later in markets that rely on that approval (Section 5, Table 4).
6. **The biggest unknown is not the market. It is the rights to the data** (consent, contracts,
   licences per datasource). It decides which options are open at all (Section 11, question 1).

## 2. What the team has (dataset version 261023)

Full detail: [note 01](market-strategy-ultrasound-ai-notes/01-own-dataset-position.md).

Table 1. Label volume by clinical area, dataset version 261023 (counts of crops that carry the
label at least once, from the committed label record of 2026-11-03; polygon labels unless stated).

| Area | Strongest labels (crops) | Volume | Commercial reading [A] |
|---|---|---|---|
| Liver anatomy | liver 18,028; hepatic duct 8,582; hepatic blood duct 2,997; portal vein 2,431 | High | Basis for organ recognition, guidance, measurement |
| Liver, diffuse disease | steatosis grade 0: 6,436; grade 1: 8,030; grade 2: 1,803; grade 3: 202; cirrhosis 1,805; hepatitis 501 | High, but grade 3 is thin | Fat grading from the plain image; visual grades, no MRI or biopsy reference known |
| Liver, focal findings | hepatoma 1,679; stone 301; hemangioma 236; cyst 133 | Medium | Lesion flagging; reference standard unknown |
| Liver signs | about 30 sign labels, e.g. coarse surface 1,769; geographic background 1,604; narrowed vessels 1,543 | Medium, rare elsewhere | Explainable output ("why this grade"); a differentiator |
| Kidney | kidney 11,352; renal calculus 1,963; nephritis 1,849; hydronephrosis 1,303; cyst disease 366; carcinoma 152 | High | Hydronephrosis and stone flags fit point-of-care use |
| Gallbladder | gallbladder 2,762; cholecystitis 1,098; stone 409; polyp 287; tumour 140 | Medium | Right-upper-abdomen package with liver |
| Other upper abdomen | stomach 4,195; intestine 3,068; spleen 1,226; diaphragm 1,048 | Medium | Organ recognition |
| Breast | tumour 2,509; abscess 140 | Medium, one project | Crowded market (Koios, Samsung, See-Mode); not a wedge |
| Pelvis, thyroid, prostate, knee, spine, lung | mostly under 500 crops per label, many under 100 | Low | Not product-ready |
| Image quality and exclusion | about 20 labels, e.g. not ultrasound 2,769; low resolution 5,536; anatomy unclear 3,124 | High | Quality gate, a needed part of any product |

Three limits that matter for sales, all [A] until checked:

- **Rights.** The dataset holds no record of origin, consent, contract or licence (task-crop
  table read on 2026-12-01 with the user's ok; note 01, Section 5). By folder layout, at least 13
  of the 72 datasources with 5,172 images (17.6%) look like public downloads whose licences need a
  check each, and 49 datasources with 17,262 images (58.6%) carry no origin hint. Two labelling
  projects are named for book images. A product or a data licence needs commercial rights per
  datasource. [DEC-143](../decisions/DEC-143-public-sets-no-licence-usable.md) (public sets with no licence stated count as usable, stated licences still
  bind) is a research rule; it is not a commercial clearance.
- **Reference standard.** Labels are readers' judgements on still images. Regulators and buyers
  ask for an outside reference (MRI-PDFF or biopsy for fat, pathology or follow-up for lesions).
- **Device and patient spread.** Regulators ask for performance by device maker, site, sex, age
  and body size. Whether the 72 datasources carry that information is not known to me.

## 3. Market structure

Full detail and all links: [note 02](market-strategy-ultrasound-ai-notes/02-market-players-features.md).

Table 2. Market size estimates for 2025, by segment (US dollars; each firm defines the segment
differently, so the ranges are wide and no single figure should be quoted alone).

| Segment | 2025 estimates | Growth per year claimed | Mark |
|---|---|---|---|
| AI in ultrasound | $1.0B to $2.6B (nine firms) | 7% to 29% | [S] |
| AI in medical imaging, all modalities | about $1.4B forecast for 2026 by Signify Research (made in 2022); $2.4B to $2.6B for 2026 by two other firms | not comparable | [S] |
| Ultrasound machines | $7.1B to $12.3B | 3% to 7% | [S] |
| Handheld ultrasound | $0.4B to $0.65B | 6% to 12% | [S] |

Reading [A]: the software money is a small share of the machine money. Most "AI in ultrasound"
figures above include AI sold inside machines. A stand-alone ultrasound AI vendor addresses a
market of hundreds of millions of dollars worldwide, not billions.

**Who pays, and how** [S unless marked]:

- **The device maker**, who bundles AI to sell machines. The maker usually offers the partner's AI
  as an optional extra and is weaker at selling software than hardware (Signify Research).
- **The provider** (hospital, imaging chain, clinic), from its own budget, when AI saves staff time
  or lets less-trained staff scan. US practices reporting any AI use rose from 46% (2023) to 89%
  (2026), much of it for non-reading tasks; cost, integration and thin evidence are the named
  barriers.
- **An insurer or public payer**, rarely. See Section 5.
- **A donor**, in low-income settings: Gates Foundation grants of $1M to $5M each for AI ultrasound
  (Clarius, Bloom Standard, Trivitron, Clinton Health Access Initiative), with a target device
  price of $1,000 to $5,000.
- **A drug company**, for trial imaging and patient finding, since two drugs for fatty-liver
  hepatitis are now approved (resmetirom in March 2024; semaglutide per a later review) [S].

**Funding and deals** [S]: Aidoc raised $150M (April 2026); RadNet agreed to buy Gleamer for up to
$270M (2026) and bought iCAD for $110M (2025); average ultrasound AI round about $15M in 2025;
Ultromics $55M, UltraSight $24M (September 2026). One tracker reports disclosed imaging AI funding
down 31% year on year in 2026 (unverified). Bayer left the radiology AI platform business in
September 2025, which removed a sales channel that small vendors used.

## 4. Players and feature trends

Table 3. Player groups in ultrasound AI and radiology AI, and what each means for the team.

| Group | Examples [S] | What they do | Meaning for the team [A] |
|---|---|---|---|
| Large machine makers | GE HealthCare, Philips, Siemens Healthineers, Canon, Samsung Medison, Fujifilm, Mindray | Build or buy AI; ship it on the machine (GE: automatic labels for liver, gallbladder, right kidney; Siemens: abdomen AI with automatic measurements) | Competitors for features; possible acquirers; hard to sell to |
| Mid-size and handheld makers | Butterfly (30 software partners, 4 with US clearance, 11 chip partners), Clarius, Exo, makers in China, Korea, India | Need AI features to keep up; run partner programmes | **Best first channel** |
| Liver-specific devices | Echosens (FibroScan), Sonic Incytes (Velacur ONE cleared August 2025), E-Scopics (Hepatoscope), Oncoustics (pivotal study, not cleared as far as found) | Measure liver fat and stiffness against MRI-PDFF | Own the "quantify liver fat" claim; do not attack head-on |
| Ultrasound AI specialists | Ultromics, Us2.ai, UltraSight (heart); Sonio, BrightHeart (pregnancy); Koios, See-Mode (breast, thyroid); ThinkSono (leg veins) | One organ each, mostly heart, pregnancy, breast, thyroid | **General abdomen is less crowded** among specialists |
| Radiology AI at scale | Aidoc, Lunit, Qure.ai, Harrison.ai, DeepHealth (RadNet), Gleamer | CT, X-ray, mammography; moving to whole-workflow suites | Shows the path: consolidation, workflow over single findings |
| Data sellers | Segmed (60M+ records), Gradient Health, Protege, HOPPR | Sell or broker imaging data for AI training | Scale the team cannot match; possible buyers of labelled subsets |
| Open models and data | EchoCare (4.5M images, open) [P], EchoPrime (12M video-report pairs), EchoVLM | Foundation models, report writing | Lowers the value of raw data; raises the value of labels and evidence |

**Feature trends** (2024 to 2026) [S unless marked]:

1. **Guidance for non-experts**: live organ recognition, view quality scores, "move the probe"
   prompts. First US clearance for AI-guided vein-clot scanning by non-experts reported July 2026.
2. **Automatic measurement and labelling** on the machine, sold as time saving.
3. **Quantification** in place of visual grades (liver fat fraction, stiffness).
4. **Report drafting** by vision-language models; Japan's regulator published principles for
   generative AI devices (October 2026).
5. **Foundation models** trained on millions of unlabelled images, then tuned with few labels.
6. **Planned model updates**: the US regulator's final guidance lets a maker pre-agree future
   model changes (a "predetermined change control plan") [P]. This makes a growing dataset
   usable after clearance, without a new filing for each update.
7. **Workflow platforms** over single algorithms; buyers want one contract and one integration.
8. **AI as standard equipment**, hence price pressure on single features.

## 5. Barriers by region, and how to use the differences

Full detail and links: [note 03](market-strategy-ultrasound-ai-notes/03-regions-regulation-payment.md).

Table 4. Regions compared on regulation, payment and purchasing power, with the use the team can
make of each (my reading in the last column is [A]).

| Region | Regulatory route and effort | Who pays for AI | Buyer strength | Use for the team |
|---|---|---|---|---|
| United States | 510(k); fee for 2027 is $28,653, or $7,163 for a small business, plus $13,785 yearly registration [P]; change-plan guidance final [P] | Almost no insurer payment for imaging AI (two codes, both heart CT) [S] | Highest prices; long sales cycles | **Anchor approval later**, mainly because others rely on it; sell through device makers |
| European Union | MDR via a notified body: average 19.5 months for the quality system and 21.8 months for the technical file; average fees €136,981 and €176,202 (all device types) [P]. AI Act duties for device AI likely moved to 2 August 2028 (provisional agreement, check adoption) [S] | No general AI payment | Tender-driven, price-sensitive | **Not first.** Enter after an anchor approval, with a distributor |
| United Kingdom | Own rules; reliance on US, Canadian and Australian approvals planned from 2027 (not final) [S]; regulator's test programme "AI Airlock" has three-year funding for its next phase [P] | National health service budgets | Slow, evidence-driven | Second-wave market through reliance |
| Japan | Regulator approval; partner normally needed | Facility add-on fee for listed AI since 2022 (example: 340 points, ¥3,400) [S] | High; abdominal ultrasound is part of routine health checks; one cohort of 5,436 people found fatty liver in about 46% of men and 22% of women [S] | **High-fit market** for a liver and abdomen pre-read tool, with a local partner |
| South Korea | Regulator approval; a faster market-entry route since 26 January 2026 [S] | Few AI devices covered by insurance; proposed fees KRW 1,000 to 16,000 [S] | High; strong local vendors (Lunit, VUNO) | Partner or device-maker route; home of Samsung Medison |
| China | Highest device class for diagnostic AI; over 120 such approvals [S]; data must largely stay in the country [M] | No extra charge allowed for AI assistance, ultrasound included [S] | Huge volume, low price, strong local makers | **Sell to Chinese machine makers for their export models**, not to Chinese hospitals |
| India | Software guidance final July 2026; asks for evaluation in the local population [S] | Out of pocket and private chains | Very price-sensitive; huge volume | **Data and evidence partner** country; low-price volume product |
| Southeast Asia | Singapore: mature regulator, reliance with Malaysia; Malaysia and Thailand signed reliance (April 2026); Indonesia issued a software and AI guideline in 2026; Vietnam has no AI-specific route [S] | Mostly providers | Mixed; private hospital chains can pay | **Singapore as regulatory base**; chains in Thailand, Vietnam, Indonesia as early customers |
| Gulf states | Saudi Arabia accepts approvals from the US, EU, UK, Japan, Canada and Australia to shorten its own review [P]; own AI guidance (MDS-G010) | Government and large private groups | High budgets, fast decisions | **Early high-price market** once any accepted approval exists |
| Latin America | Brazil: software rule RDC 657/2022, AI revision pending [S] | Mixed | Medium | Later, with a distributor |
| Low-income settings | Often rely on other regulators or WHO | Donors | Device price target $1,000 to $5,000 [S] | Grant money and data access, not profit |

**Six ways to use the differences** [A]:

1. **Split where you learn from where you earn.** Collect data and run reader studies in
   high-volume, lower-cost countries (India, Southeast Asia); sell at higher prices in Japan, the
   Gulf and, later, the US.
2. **Chain approvals.** One approval from an accepted regulator opens Saudi Arabia today [P] and,
   if the plans hold, the UK from 2027 [S]. Pick the first regulator for how many others accept it.
3. **Follow the payment rule, not the population.** China bans an extra AI charge, so the buyer
   there is the machine maker. Japan pays facilities an add-on, so the buyer there is the hospital.
4. **Ride the health-check habit of East Asia.** Routine abdominal ultrasound produces many normal
   and fatty-liver scans read under time pressure; a pre-read and quality tool fits, and the
   Japanese screening manual's organ list (liver, biliary tract, pancreas, spleen, kidneys, aorta)
   overlaps the team's labels except pancreas and aorta [S].
5. **Sell to the makers who cannot build AI themselves.** The large makers build or buy; mid-size
   and handheld makers partner.
6. **Use the EU delay.** The AI Act date for device AI likely moves to 2028; MDR stays slow. Enter
   the EU after revenue elsewhere.

## 6. Strategic options

Table 5. Six business options compared (scores are my judgement [A]: ++ strong, + fair, - weak).

| Option | Revenue speed | Regulatory load | Grows the dataset | Defensible | Main risk |
|---|---|---|---|---|---|
| A. License the dataset or sell labelling | + | none | - (data leaves) | - | Rights unclear; 29,468 images is small beside brokers and open sets |
| B. Software component for device makers (white-label, embedded) | + | shared with the maker | ++ if the contract returns data | + | Maker treats it as an optional extra; low price per unit |
| C. Own regulated product sold to providers | - | full | ++ | ++ | Cost and time before first sale; no insurer payment |
| D. Non-device tools: training of scanners, scan-quality audit, research software | ++ | none or light | + | - | Small market; must not drift into diagnosis claims |
| E. Services to drug companies (liver trial imaging, patient finding) | + | light | + | + | Needs clinical partners and trial-grade process |
| F. Own foundation model or platform | - | n/a | + | ++ if achieved | Needs capital and data at a scale the team lacks |

## 7. Recommendation

**Do B first, with D as early cash, and prepare C. Keep A and E as side lines. Do not start F.**

The product: an **abdominal ultrasound assistant** with three layers.

1. *Find and check*: recognises liver, kidney, gallbladder, spleen, vessels; scores scan quality;
   rejects non-ultrasound or unusable frames.
2. *Grade*: liver fat grade from the plain image, shown with the signs that support it.
3. *Flag*: possible hydronephrosis, kidney stone, gallstone, gallbladder inflammation, focal liver
   lesion, fluid.

Why this and not something else [A]:

- **It matches the data.** Layers 1 and 2 use the team's largest label groups. Layer 3 uses the
  medium ones and can ship later.
- **It matches where the market is going**: guidance for non-experts and AI as a standard machine
  feature, in the body area where few specialists compete.
- **It does not depend on insurer payment**, which is absent in most regions.
- **It avoids the crowded claim.** "Liver fat fraction against MRI" belongs to dedicated devices
  with outside reference data. A visual grade for machines that lack those tools (older, low-end,
  handheld) is a different, open position.
- **It creates the data loop** (below), which licensing the dataset would not.

**The data-growing position** is a contract design, not a technology [A]:

1. Every device-maker and clinic contract returns de-identified images, the model's output and the
   user's correction. Price is traded for data: a lower fee for partners who return data.
2. A second reading or an outside reference (MRI-PDFF, lab values, follow-up) is collected for a
   sample at partner sites. This is what the present dataset lacks.
3. Video clips and device details are captured from the start.
4. Where data may not leave a country, training runs inside it; only model updates leave.
5. The team's labelling process (38 projects so far) is the engine; active learning sends only
   uncertain cases to readers.
6. A change plan filed with the regulator [P] lets the product improve from this data without a
   new filing each time.

## 8. Staged plan

Table 6. Stages, what must be true to pass each gate, and what is spent (cost ranges are my
estimates [A], excluding salaries already paid).

| Stage | Months | Work | Gate to pass | Extra cost [A] |
|---|---|---|---|---|
| 0. Foundations | 0 to 3 | Rights audit per datasource; 15 to 20 interviews with device makers and clinic chains; benchmark own models against an open foundation model on own test set; choose entity and first regulator | Clean-rights subset identified; 3 makers willing to test | under $30k |
| 1. Proof with partners | 3 to 9 | Software kit for layers 1 and 2, labelled "research use"; one paid pilot with a maker and one with a clinic chain; non-device tool for sale (training or quality audit); start the quality system | One signed contract with a data-return clause; first revenue | $50k to $150k |
| 2. First regulated product | 9 to 18 | Multi-site study with outside reference; first approval in the chosen base country, or under the maker's own approval; peer-reviewed paper (66% of CE-marked radiology AI products had one in 2023 [P]) | Approval in hand; 3 paying customers; dataset growing each month from partners | $300k to $800k |
| 3. Anchor approval and reliance | 18 to 36 | US 510(k) with a change plan, or CE; then Gulf, UK and Southeast Asia by reliance; add layer 3; first drug-company service contract | Anchor approval; repeat revenue covers the regulatory team | $1M to $3M |
| 4. Scale or exit | 36+ | Own sales in 2 to 3 regions, or sale to a machine maker. Comparable prices: about $51M and $92.7M for ultrasound AI firms [S] | Decision by the owners | by plan |

Stop rules [A]: if no device maker signs a paid pilot by month 9, switch the lead option to D plus
E and treat B as failed. If the rights audit clears less than half of the data, Stage 1 must start
with new, contracted data collection before any product claim.

## 9. Scenarios

Table 7. What to do at three investment levels (amounts are for the next 24 months, my estimates [A]).

| Level | Budget | Do | Do not | Realistic result at 24 months |
|---|---|---|---|---|
| Lean | under $0.3M | Stages 0 and 1; options B (pilot only) and D; ride on a maker's approval; apply for donor or public grants | Own regulatory filing; own sales team | 1 to 2 partner contracts, first revenue, growing dataset, a fundable story |
| Medium | $1M to $3M | Stages 0 to 2 and the start of 3; own quality system; one own approval in the base country; multi-site study | US and EU at once | Approved product, 3 to 10 customers, approval file reusable for reliance |
| High | $8M to $20M | Stages 0 to 3 in parallel; US 510(k) and CE; layer 3; sales in two regions; drug-company services | Foundation model from scratch | Anchor approvals, multi-region revenue, credible acquisition target |

Table 8. Where to incorporate, by what each place gives (my reading [A]; tax and company law were
not researched and need a local adviser).

| Base | Gives | Costs or limits | Fits when |
|---|---|---|---|
| Singapore | Regulator at the WHO's top maturity level, reliance links in the region, door to Southeast Asian chains [S] | Small home market | Default for an Asia-first plan |
| United States | Access to the largest market and investors; needed sooner or later for 510(k) sales | Highest cost; no insurer payment for the product | High-investment scenario, or US customers first |
| EU country | Legal maker status for CE; public grants | Slow MDR (about 20 months average) [P] | A European clinical partner leads |
| Gulf (Saudi Arabia, UAE) | Fast, well-funded buyers; reliance on six regulators [P] | Needs an approval from elsewhere first | Second entity for sales, not the first |
| India | Low-cost data and studies; large volume | Local-population evidence required [S]; low prices | Data and study base next to a sales base elsewhere |
| China | Machine makers as customers | Highest device class, no AI surcharge [S], data stays inside [M] | Only as supplier to makers' export models |
| The team's present country | No set-up cost; existing clinical contacts | Depends on the country | Always keep as the development base |

## 10. Risks and what would change the plan

- **Machine makers give AI away.** Then sell layer 1 cheaply and earn on layers 2 and 3 and on
  the data-return terms. Watch: price lists of GE, Mindray, Samsung entry-level machines.
- **Open foundation models close the gap.** Test this in Stage 0. If an open model tuned on a
  small labelled set matches the team's models, the value sits in labels, evidence and channel,
  and the plan stands; data volume alone would then be worth little.
- **Rights turn out weak.** See the stop rule in Section 8.
- **A partner keeps the data.** Make data return a signed term before any integration work.
- **Visual fat grades are not accepted clinically.** Then position layer 2 as triage to a
  quantitative test, and collect MRI-PDFF pairs at one site.
- **Rules move.** EU AI Act dates, UK reliance and the Korean route are all in motion; re-check
  each before spending on it.

## 11. Questions, answered by the user on 2026-12-01

The user accepted the three defaults ("ok") and told the session to work on its own.

1. **Data rights: answered, and the audit hit a wall.** The task-crop table of dataset version
   261023 was read. It holds no rights information (note 01, Section 5). The audit needs a rights
   register filled by the people who collected each datasource; the 20 largest datasources cover
   73.2% of the images. **Open: who fills it.**
2. **Base country: default accepted.** Development stays where it is; Singapore is the assumed
   regulatory and sales base. Tax and company law still need a local adviser.
3. **Investment level: default accepted.** Lean for 9 months (Stage 0, foundations, and Stage 1,
   proof with partners, of Table 6), then a decision on the medium level with the pilot results.

## 12. Limits of this study

- Most market facts are [S]: summaries of pages I did not open. Eleven sources refused automated
  download (listed in the papers index). Market-size figures come from vendors of paid reports and
  disagree by a factor of two to three.
- No paid market report was bought or read. The papers index lists the ones worth buying.
- Costs, scores, stage lengths and the scenario results are my estimates [A].
- Not researched: tax and company law, export controls, exact data-protection rules per country,
  price points of competing products, clinical guideline positions on AI.
- The label counts come from committed aggregates of 2026-11-03; only the per-datasource counts of
  note 01, Section 5, come from a fresh read.
