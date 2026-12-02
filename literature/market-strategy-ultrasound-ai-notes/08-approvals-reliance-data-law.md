# Note 08: approvals, which country accepts whose approval, data law, and the choice of base country

Part of version 2 of the [market and strategy study](../market-strategy-ultrasound-ai-study-v2.md)
(ultrasound AI market, staged plan from dataset to sales), written 2026-12-02 by Claude (Fable 5.2).

Evidence marks, as in the study: **[P]** primary document read by me; **[S]** web-search summary of
the linked page, page not opened by me; **[A]** my assumption; **[M]** from memory, unverified.
Rules in this area change often. Check each one on the regulator's own page before money is spent
on it. This is not legal advice.

**This note corrects version 1** on two points:

1. Version 1 said that Saudi Arabia accepts approvals from six regulators to shorten its review.
   The Saudi guidance, read in full, **excludes approvals that rest on similarity to an earlier
   device, which is what a US 510(k) is**, and says that software and AI devices may be excluded
   case by case. Section 2 has the text.
2. Version 1 said the EU delay of the AI Act's duties was a provisional agreement. It is now law
   (Section 4).

Terms: "reliance" means that a regulator shortens its own review because another regulator it
trusts has already approved the same device. "510(k)" is the US clearance route for a device
similar to one already on the market (its "predicate").

## 1. Which market accepts whose approval

Table 1. Reliance routes relevant to AI software for ultrasound, as found on 2026-12-01 and
2026-12-02 (rows: the market to enter; "yes" means the route exists for medical devices in
general, not that an AI product is sure to qualify).

| Market | Accepts US clearance | Accepts EU certificate | Accepts Singapore registration | Accepts Australian approval | Conditions and notes | Mark |
|---|---|---|---|---|---|---|
| Singapore | yes (shorter routes) | yes | n/a | yes | Needs the same labelled use; Malaysia's registration also accepted. The sources I read confirm the shorter routes but do not list the accepted regulators; the three "yes" entries are from memory | [S], list [M] |
| Malaysia | yes | yes | **yes** (added 2025; programme in full use since 11 March 2026) | yes | Also Japan, Canada, United Kingdom, Thailand; review about 30 instead of 60 working days | [S] |
| Thailand | not checked | not checked | **yes** | not checked | Thailand and Malaysia accept each other since 1 May 2026 | [S] |
| Australia | yes, including 510(k) decisions | yes | **yes** (added in the 2026 guidance) | n/a | Same design and intended purpose required | [S] |
| Vietnam | yes | yes | not listed | yes | Quick route of 10 days instead of 45 with a certificate from a reference country; sources differ on the list (Japan, Canada, South Korea, United Kingdom, Switzerland also named) | [S] |
| Brazil | yes | not listed | not listed | yes | For the two higher device classes; also Canada and Japan; not if that approval was itself a shortened one | [S] |
| United Kingdom | planned from 2027, software cleared by 510(k) included "subject to the demonstration of entire equivalence" | deferred, more consultation | no | planned | Also Canada; needs Parliament | [S] |
| Saudi Arabia | **no for a 510(k)**; yes for other US approval types | yes | no | yes | Also Canada, Japan, United Kingdom. Excludes approvals based on a predicate, and self-registration; software and AI devices "may be excluded"; 35 to 60 working days | **[P]** |
| India | helps, but local evaluation is asked for | helps | not found | helps | 2026 guidance asks for evaluation in populations and settings that represent India | [S] |
| EU, United States, Japan, South Korea, China | no | no | no | no | Each needs its own full approval | [P] for the US and EU process; [M] for the rest |

Sources: Malaysia ([Emergo](https://www.emergobyul.com/news/medical-device-authority-malaysia-releases-second-revised-guidance-expanded-recognition),
[Singapore regulator](https://www.hsa.gov.sg/international-collaboration/md/regulatory-reliance/));
Thailand ([Malaysian regulator](https://www.mda.gov.my/index.php/ms/pengumuman/1795-joint-pengumuman-by-medical-device-authority-mda-malaysia-and-thai-food-and-drug-administration-thai-fda-thailand-on-1-may-2026));
Australia ([guidance of 2026](https://www.tga.gov.au/sites/default/files/2026-05/use-market-authorisation-evidence-comparable-overseas-regulators-medical-devices-including-ivds.pdf));
Vietnam ([Tilleke and Gibbins](https://www.tilleke.com/insights/new-regulations-on-medical-device-management-in-vietnam/),
[Baker McKenzie](https://insightplus.bakermckenzie.com/bm/healthcare-life-sciences/vietnam-new-decree-on-management-of-medical-devices));
Brazil ([regulator's page](https://www.gov.br/anvisa/en/international-position/regulatory-reliance));
United Kingdom ([government response](https://www.gov.uk/government/consultations/consultation-on-medical-devices-regulations-routes-to-market-and-in-vitro-diagnostic-devices/outcome/response-to-international-reliance-ukca-marking-and-in-vitro-diagnostic-devices-consultation-proposal));
Saudi Arabia ([MDS-G030, version of 9 September 2026](https://www.sfda.gov.sa/sites/default/files/2026-09/MDS-G030.pdf)).

**Reading.**

1. **No single approval opens everything.** A US 510(k) opens the most doors in Asia, Australia,
   Brazil and (planned) the United Kingdom, but not Saudi Arabia's short route and not the EU.
2. **A Singapore registration is a real regional key**: Malaysia, Thailand and Australia accept it.
   It is not accepted in Vietnam's quick route, Brazil, the Gulf or the United Kingdom.
3. **An Australian approval is accepted in more places than a Singapore one** (Vietnam, Brazil,
   Saudi Arabia, Malaysia, planned United Kingdom). Australia in turn accepts Singapore. Whether an
   Australian approval obtained on Singapore evidence is then accepted further on is not
   established; Brazil's rule suggests it would not be.
4. **For the Gulf, the useful prior approval is an EU certificate or an Australian, Canadian or
   Japanese approval, not a 510(k).**

## 2. Saudi Arabia: the text behind the correction

From the Saudi reliance guidance (MDS-G030, version 1, 9 September 2026) [P]:

- Eligible: a valid approval from at least one recognised regulator (Australia, Canada, EU national
  authorities, Japan, United Kingdom, United States), with identical design, manufacturing and
  intended use.
- **Not eligible**: "Self-Registration Routes"; "Equivalence to a Predicate Routes: products
  granted market access primarily by demonstrating substantial equivalence to a predicate device";
  custom-made devices; products with open safety actions.
- "Software as a Medical Device (SaMD) & AI-enabled Medical Device (AIeMD): SaMD and AIeMD may be
  excluded from the reliance pathway based on their intended use, level of risk, novelty,
  complexity, or other regulatory considerations".
- Timeline on the route: 35 to 60 working days. Audit reports of the international single-audit
  programme (MDSAP) are accepted as proof of the quality system.

## 3. Singapore as the first own approval

- **Fees** [S] (secondary sources of March 2026; the regulator's own site refused my automated
  reading): application fee S$560 for classes B to D; evaluation on the full route S$3,900 (class
  B), S$6,250 (class C), S$12,000 (class D); on the shorter "abridged" route S$2,010, S$3,900,
  S$6,250 with target times of 100, 160 and 220 working days; yearly listing S$39, S$67, S$134
  ([fee summary](https://aseanmedipass.com/singapore-hsa-medical-device-registration-fees-timelines/),
  [second summary](https://pureglobal.ai/singapore/medical-device/government-fees)).
  Target times of the full route were not found.
- **Standing** [S]: first regulator at the top maturity level of the World Health Organization for
  devices (March 2026); software guideline updated December 2025; a test scheme for AI software in
  public hospitals (2026).
- **Class of the team's product**: not determined. My guess is class B for organ recognition and
  scan quality, class B or C for a fat grade or finding flags [A].
- **Grants** [S]: the government's start-up grant for technology is capped at S$400,000 for a proof
  of concept and S$800,000 for a proof of value (information sheet of April 2025); 84 and 99 such
  awards were made from 2017 to 2025
  ([information sheet](https://nhic.sg/files/Downloadable%20Files/Innovation_to_Startup__I2START__grant_information_sheet_NHIC_2025.pdf)).

## 4. United States, EU, United Kingdom

- **United States** [P] ([note 04](04-us-clearance-census.md), the census of ultrasound AI cleared
  in the United States): median 119 days from receipt to decision for ultrasound AI in 2024 to 2026
  (n = 117); the scan-guidance device type has been extended to leg veins and lung with the first
  heart device as predicate; a plan for later model changes was cleared together with one such
  device. The guidance on the whole life cycle of AI devices is still a draft (January 2025);
  finishing it leads the regulator's list for fiscal year 2027 [S]
  ([RAPS](https://www.raps.org/resource/fda-s-device-center-releases-guidance-agenda-for-fy-2027.html)).
  Plans for later changes were part of about 5% of AI devices authorised in 2023 to 2025 and of 12
  of 86 in the second quarter of 2026 [S]
  ([RAPS](https://www.raps.org/resource/study-finds-low-pccp-utilization-among-ai-enabled-devices.html),
  [tracker](https://innolitics.com/articles/q-ai-ml-fda-clearances-and-de-novos/)).
- **EU**: certification under the Medical Device Regulation took 19.5 months (quality system) and
  21.8 months (technical file) on average in the industry survey of 2024 [P]. The AI Act's duties
  for AI inside medical devices now start on **2 August 2028**: Regulation (EU) 2026/1744 was
  adopted by Parliament on 16 June 2026 and by the Council on 29 June 2026, published on 24 July
  2026 and in force since 27 July 2026 [S]
  ([White and Case](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act),
  [Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/)).
  I did not read the Official Journal text.
- **United Kingdom**: reliance routes planned from 2027 (Table 1); the regulator's test programme
  for AI devices has three-year funding for its next phase [P].

## 5. Data law: what the data loop must respect

Table 2. Rules on health data that affect collecting ultrasound images for AI and moving them
across borders ([S] unless marked; summaries by law firms).

| Country | Rule | Effect on the plan |
|---|---|---|
| Vietnam | Personal data protection law (Law 91/2025), in force 1 January 2026. Health data is sensitive. A transfer abroad needs a transfer impact assessment; storage on a server abroad counts as a transfer; fines for transfer violations up to 5% of last year's revenue ([DLA Piper](https://www.dlapiperdataprotection.com/?c=VN&t=law)) | Plan for training inside the country, or file the assessment before any image leaves |
| India | Data protection rules notified in November 2025, phased in to May 2027. Transfers abroad are allowed unless the government restricts a country; the cross-border duties start on 13 May 2027; research use has an exemption according to one source ([Hogan Lovells](https://www.hoganlovells.com/en/publications/indias-digital-personal-data-protection-act-2023-brought-into-force-)) | The most open large country for data work today; watch 2027 |
| China | Health data is sensitive; three official mechanisms for transfer abroad; local lists of data that may not leave; extra rules when AI training data moves ([Atlantic Council](https://www.atlanticcouncil.org/in-depth-research-reports/report/balancing-openness-and-control-cross-border-health-data-and-ai-governance-in-china/)) | Treat data as staying in China |
| Japan | Pseudonymised medical data may be used for research and AI, but only through certified bodies (law amended 2023, in force 2024); health ministry guidelines of September 2024 on data for AI research ([IBA](https://www.ibanet.org/japan-health-data-reforms-ai)) | Work through a certified partner or with hospital consent |
| EU | General Data Protection Regulation; a European health data space for secondary use from 2029 [M] | Costly for a small outside vendor; not a first data source |
| United States | De-identification under the health privacy law allows data licensing [M] | Possible but expensive; data brokers exist |
| Singapore, Thailand, Indonesia, Malaysia, Philippines | Each has a general data protection law [M]; details not researched | Check before the first site contract |

**Design rule that follows** [A]: write every site contract so that (a) patients consent to use
for product development, (b) images are stripped of identity at the site, (c) the model can be
trained at the site or in the country when images may not leave, and (d) only the trained model
and summary statistics cross the border.

## 6. Where to incorporate: facts by candidate base

Table 3. Facts about candidate base countries that bear on this plan (company law and tax were not
researched; "base" means where the legal maker of the product sits).

| Base | Regulatory and reliance facts | Money facts | Fits when |
|---|---|---|---|
| Singapore | Cheap, respected first registration; accepted by Malaysia, Thailand, Australia (Table 1) | Start-up grants capped at S$400,000 and S$800,000 [S] | Asia-first plan; default of this study |
| United States | Own clearance needed for the US and valued by buyers ([note 07](07-money-payment-prices-deals-models.md), Section 4: all six acquired firms held US clearances) | Federal small-business research grants need majority ownership by US citizens or residents; the programme was renewed on 13 April 2026 [S] ([CRS](https://www.everycrsreport.com/reports/IN12705.html)) | A US investor or customer leads |
| EU member state | Own certificate needed; about 20 months on average [P]; AI Act duties from August 2028 [S] | The EU's accelerator gives grants up to €2.5 million plus €1 to €10 million equity; about 3% of applicants succeed; a company from outside must move in before the second stage [S] ([EIC](https://eic.ec.europa.eu/eic-funding-opportunities/eic-accelerator_en)) | A European hospital partner leads |
| United Kingdom | Reliance on US, Canadian and Australian approvals planned from 2027 [S]; test programme for AI devices [P] | Not researched | Second-wave sales base |
| Gulf (Saudi Arabia, UAE) | Short route does not take a 510(k) and may exclude AI software [P] | Not researched | Sales office after an EU or Australian approval |
| India | Asks for local evaluation [S]; most open for data work (Table 2) | Lowest study costs [A] | Data and study base beside a legal base elsewhere |
| The team's present country | Unknown to me | No set-up cost | Always the development base |

## 7. Limits

- Table 1 rests on summaries by law firms and consultancies, except the Saudi row. The lists of
  accepted regulators change; Vietnam's list differs between two sources.
- Whether each reliance route accepts AI software in practice was not checked anywhere except Saudi
  Arabia, where the text says it may not.
- Device class in each country, and whether a scan-quality tool for training counts as a medical
  device at all, need a regulatory adviser.
- Japan, South Korea, China, Canada, Indonesia and the Philippines were not researched beyond
  [note 03](03-regions-regulation-payment.md) (regions: regulation and payment, version 1).
