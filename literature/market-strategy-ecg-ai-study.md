# Market and strategy study: ECG AI next to ultrasound AI, and a staged plan for both

- Date: 2026-12-01. Written by Claude (Fable 5.2) at the user's request, in the role of market and
  business strategist of the team (an AI vendor that has invested in an ultrasound dataset and now
  considers ECG AI as a second focus). ECG = electrocardiogram, the recording of the heart's
  electrical signal.
- Question: should the team add ECG AI, and if so how, in which regions and in which order, at
  several investment levels and for several countries the team can incorporate in or cooperate with?
- Builds on the [ultrasound study](market-strategy-ultrasound-ai-study.md) of the same day (ultrasound
  AI market and a staged plan from dataset to sales), version 1 as committed. Its accepted defaults
  stay: a lean budget for 9 months, development where it is, Singapore as the assumed regulatory and
  sales base. A second version of that study is being written in another session; this study does
  not depend on it and changes none of its files.
- How: 50 web searches on 2026-12-01; 8 primary pages read through the page-fetch tool (2 more
  refused the fetch); three tables of dataset version 261023 read in memory with the user's ok of
  2026-12-01, aggregates only ([note 01](market-strategy-ecg-ai-notes/01-own-dataset-by-image.md)).
  No image was opened. No ECG data and no document was downloaded.
- The user stated on 2026-12-01 that the team has no ECG data, no ECG device and no heart-specialist
  partner today.
- **Status.** This study only proposes. No decision record and no board task exists.
- Detail and sources are in three notes:
  [01 own dataset by image](market-strategy-ecg-ai-notes/01-own-dataset-by-image.md),
  [02 ECG market, players, data](market-strategy-ecg-ai-notes/02-ecg-market-players-data.md),
  [03 ECG by region](market-strategy-ecg-ai-notes/03-ecg-regions-regulation-payment.md).

**Evidence marks used in every table and claim** (labels of this study only):

- **[P]** primary page read on 2026-12-01 through the page-fetch tool; its wording is quoted in the notes.
- **[S]** web-search summary of the linked page; I did not open the page itself. Treat as a lead
  to verify before it carries a decision.
- **[A]** my own assumption or estimate. Not a fact.
- **[M]** from memory, unverified.

Abbreviations: 12-lead ECG = the standard 10-second recording with ten electrodes, made in clinics
and hospitals; single-lead ECG = the simpler signal of a watch or patch; SaMD = software as a
medical device (software that is itself the regulated product); FDA 510(k) = the US clearance route
for a device similar to one already on the market; De Novo = the US route for a new kind of device;
QMS = quality management system (ISO 13485); MIT licence, CC BY 4.0 = licences that allow commercial
use with credit.

**How the analysis is ordered.** Own assets (Section 2); the two signals compared (3); the ECG
market and who pays (4); players (5); open data and models (6); regions (7); options (8);
recommendation (9); staged plan (10); scenarios (11); risks (12); questions (13); limits (14).

## 1. Summary

1. **Answer: add ECG as a small, bounded option, not as a second core.** About 4 person-weeks in the
   first 3 months, then a gate. The abdominal ultrasound assistant of the ultrasound study stays the
   core. Reason: in abdominal ultrasound the team owns something others lack (deep labels); in ECG
   it owns nothing yet.
2. **The premise is right about recording and does not carry the business conclusion.** An ECG is
   standard, automatic and can be recorded anywhere. For that same reason about 1.17 million ECGs
   are public under licences that, as I read them, allow commercial use ([P] for the licence names),
   open models carry the MIT licence [P], and about half of 97 heart-related AI software clearances
   in the US read ECGs [S]. Easy recording lowers the barrier for every entrant, not only for the
   team.
3. **ECG AI has three things ultrasound AI lacks.** A US insurer payment for the AI reading itself
   ($128.90 per analysis in hospital outpatient care [P]); randomised trials (one with deaths within
   90 days at 3.6% against 4.3% [S]); and labels that come from linked hospital records, with no
   drawing by hand. All three reward a vendor with a hospital partner.
4. **The team's dataset holds no bridge to the heart.** 26 of 29,468 images carry a heart label, in
   2 of 72 datasources, and no label names a heart disease (note 01). The bridge is the buyer:
   the same clinic records the ECG and scans the abdomen.
5. **Best-fitting ECG plays, in order** (Section 8): (a) one product for buyers who do both tests in
   one visit; (b) reading printed or photographed ECGs where machines print on paper and heart
   specialists are few, which uses the team's image skills; (c) algorithms for makers of ECG
   devices. Not for this team: an own remote-monitoring service, consumer wearables, or a head-on
   US product for hidden heart disease.
6. **Regional differences to use** (Section 7): learn where records are linked and studies are
   cheap; earn where the reading is paid (US) or budgets are large (Gulf); sell the two-test product
   where health checks are a duty (Japan: ECG in workers' yearly checks from age 35 [S]); reach
   China only through its machine makers.
7. **ECG is also a hedge.** The largest open risk of the ultrasound plan is the rights to the data.
   Public ECG data has clear licences. If the rights audit clears less than half of the ultrasound
   data, the weight of ECG should rise.
8. **The deciding unknown is a partner.** A full ECG line is justified only when a device maker asks
   for it or a hospital offers linked records.

## 2. What the team has

Full detail: [note 01](market-strategy-ecg-ai-notes/01-own-dataset-by-image.md) (tables read on 2026-12-01).

Table 1. Distinct images of dataset version 261023 by body area (n = 29,468 images, 72 datasources;
one image can count in several areas; "disease present" excludes normal grades and absence labels).

| Body area | Images with any label | Share of all images, % | Images with a disease-present label | Datasources |
|---|---:|---:|---:|---:|
| Liver and bile ducts | 18,331 | 62.2 | 12,547 | 57 |
| Kidney | 11,131 | 37.8 | 3,887 | 50 |
| Other upper and mid abdomen | 6,994 | 23.7 | 141 | 37 |
| Gallbladder | 4,467 | 15.2 | 1,373 | 41 |
| Breast | 2,933 | 10.0 | 2,652 | 9 |
| All other areas except the heart (lung, bladder, uterus, prostate, thyroid, knee, spine) | under 850 each | under 3 each | under 350 each | 3 to 8 each |
| **Heart** | **26** | **0.1** | **0** | **2** |

- **For ultrasound**: unchanged from the ultrasound study. A deep abdomen dataset, small by 2026
  standards, with unknown rights (no record of origin, consent or licence).
- **For ECG**: no ECG data, no ECG device, no heart-specialist partner (user, 2026-12-01), and no
  heart images to connect the two. Two people (team lead and one senior) with image-model
  experience, a labelling process of 38 projects, and methods for testing on unseen datasources.
- **What carries over to ECG** [A]: the testing discipline (splits by source, confidence intervals),
  the labelling engine, the planned quality system, the planned partners. What does not: the data,
  and most of the image-model know-how, except for reading printed ECGs.

## 3. The two signals compared

Table 2. ECG AI against ultrasound AI on the points that decide a business (last column: who the
point favours, my judgement [A]).

| Point | Ultrasound AI | ECG AI | Favours |
|---|---|---|---|
| Recording | Needs a trained hand; the image depends on the operator and the machine | Automatic, standard, 10 seconds; watches and patches record at home | ECG |
| Public data | One open set of 4.5 million images; few labels [ultrasound study] | About 1.17 million ECGs with commercial-use licences [P]; 10.6 million more under a restricted licence [P, S] | ECG, for every entrant alike |
| Labels | Drawn by experts, slow and costly; the team has them | Come from linked records (heart ultrasound result, lab value, outcome); only hospitals have the links | The team in ultrasound; hospital partners in ECG |
| Open models | Open foundation models exist [ultrasound study] | Open models with MIT licence [P] | Neither |
| Insurer payment | None found for ultrasound AI; two US codes, both heart CT [ultrasound study] | US: $128.90 per AI reading in hospital outpatient care [P]; monthly remote-monitoring fees [S] | ECG |
| Clinical trials | None found for abdominal ultrasound AI | Two large randomised trials with positive results; one large trial that missed its goal for low use [S] | ECG |
| Competition | Machine makers absorb features; few specialists in the general abdomen [ultrasound study] | About 48 cleared ECG AI products in the US alone [S]; funded leaders for each use | Ultrasound |
| The team's own asset | 29,468 images with 260 labels, 38 labelling projects | None | Ultrasound |
| Remote use | Hard: someone must scan | Natural | ECG |
| Size of the software market, 2025 | $1.0B to $2.6B [S] | $2.0B to $2.5B [S] | Equal |

Reading [A]: ECG is the easier field to **enter** and the harder field to **win**. The team's edge
is in the abdomen. An ECG effort pays only if it rides on that edge (same buyers, same contracts) or
on a partner the others do not have.

## 4. The ECG market and who pays

Full detail and links: [note 02](market-strategy-ecg-ai-notes/02-ecg-market-players-data.md).

Table 3. Market size estimates for 2025 around ECG (US dollars; firms define segments differently).

| Segment | 2025 estimates | Growth per year claimed | Mark |
|---|---|---|---|
| AI analysis of ECG | $2.0B to $2.5B (three firms) | 19% to 21% | [S] |
| ECG machines and management software | $6.5B to $9.2B (five firms) | about 7% | [S] |
| Heart monitoring outside the hospital | $6.6B to $8.4B; patches and worn recorders alone $2.4B | 7% to 10% | [S] |

**Four segments by where the ECG is recorded** [A for the split, S for the facts]:

1. **Hospital and clinic 12-lead ECG.** The machine already prints an automatic reading. New value
   is the detection of disease a doctor cannot see on the trace (weak heart muscle, valve disease,
   amyloid, lung pressure) and faster heart-attack triage. This is where the US pays per reading.
2. **Monitoring over days** (patch, worn recorder, bedside). A device and service business. The
   leader guides to $890M to $895M revenue for 2026 and still books a net loss [S].
3. **Consumer and handheld** (watch, pocket device). Owned by large device brands; a US rule change
   of January 2026 widens what counts as low-risk "wellness" for wearables [S].
4. **Tele-reading for places with few specialists** (India, Brazil, county networks in China).
   Very large volume at very low price: about $0.6 per test in India [S].

**Who pays, and how**:

- **An insurer**, in the US hospital outpatient setting ($128.90 [P]); monthly fees for remote
  monitoring (about $47 and $26 [S]); a new US chronic-care model with a pilot open to US-based
  makers only [P].
- **The provider**, from its own budget, where the reading saves specialist time (tele-reading) or
  the patient pays (Korea's route for non-insured new technology [S]).
- **The device maker**, who buys or licenses an algorithm to sell machines, patches or chips.
- **A government programme**: state heart-attack networks in India (more than 3,000 health centres
  [S]); a public tele-ECG network in Brazil (about 3,000 exams a day [S]).
- **No separate payment** in China, where AI is settled as part of the exam (reports conflict on
  details; note 03, Section 2).

**Evidence**: one trial found more diagnoses of weak heart muscle (2.1% against 1.6%, n = 22,641);
one found fewer deaths within 90 days (3.6% against 4.3%, n = 15,965); one in 205 UK practices
missed its goal because the tool was little used, and two thirds of flagged patients did not have
the disease [S]. Lesson [A]: accuracy is not the bottleneck. Fit into the daily routine is.

## 5. Players

Table 4. Player groups in ECG AI and what each means for the team (examples and sources: note 02,
Table 2; last column [A]).

| Group | Examples [S] | Meaning for the team |
|---|---|---|
| Remote monitoring services | iRhythm; Philips; Boston Scientific | Capital and logistics the team lacks. Avoid |
| Hidden-disease detection, 12-lead | Anumana (Mayo Clinic data); Tempus; Pathway Labs (700,000 linked pairs); Viz.ai | Won by linked hospital data. Enter only with a hospital partner, with local-population proof as the angle |
| Emergency reading from any ECG format | Powerful Medical (De Novo 2026, €40M grant) | Sets the bar for photo reading in rich markets |
| Handheld and consumer | AliveCor (39 cleared findings); Samsung watch with a Korean algorithm; Apple | Possible buyers of algorithms |
| Korean vendors | Seers, ARPI, Medical AI, DeepCardio, Wellysis | The pattern to copy for export; partners or rivals in Southeast Asia |
| Low-price volume services | Tricog (India, registered in Singapore); Lepu (China) | Price floor; the nearest rival to a Singapore-based entrant |
| Algorithm suppliers to device makers | B-Secur; AccurKardia; Medicalgorithmics; Cardiomatics; Idoven | The supplier seat for rhythm reading is taken |
| Platforms listing others' algorithms | Philips ECG AI marketplace; AliveCor with PulseAI | A later channel into the US and Europe |
| Makers of both ECG and ultrasound machines | GE HealthCare, Philips, Fukuda Denshi; mid-size makers such as Mindray and Edan in China (all [M], not checked) | **Best first channel for a two-test product** |

**Trends, 2024 to 2026** [S unless marked]:

1. From rhythm reading (a commodity) to disease the eye cannot see on the trace.
2. Payment arrives first for single, named findings with their own code.
3. Platforms inside the ECG management system decide which algorithm a hospital can switch on.
4. Reading any format: paper, scan, photo.
5. Wearables move from rhythm to heart-muscle checks (Korea, 2025).
6. Open models trained on millions of ECGs; several with public weights.
7. Small funding rounds continue (four found in 2026, each under $10M); one listed ECG AI device
   firm shows no revenue after an accumulated loss of $82.5M. Money alone does not open the market.

## 6. Open data and open models

Table 5. What a newcomer can start from without own ECG data (details and wording: note 02,
Sections 5 and 6).

| Asset | Size | Licence | Mark |
|---|---|---|---|
| PTB-XL dataset | 21,799 ECGs | CC BY 4.0 | [P] |
| MIMIC-IV-ECG dataset | about 800,000 ECGs | Open Database License 1.0, open access | [P] |
| CODE-15% dataset | 345,779 ECGs | CC BY 4.0 | [P] |
| Harvard-Emory ECG Database | 10.6 million ECGs | restricted, controlled access | [P] listing, [S] size |
| ECG-FM model | trained on 1.4 to 2.5 million ECG segments, by paper version [S] | MIT | [P] |
| ECGFounder model | trained on about 10.7 million ECGs [S] | MIT on the model card; its training data is restricted | [P] |
| Synthetic generator and 35,595 real images of printed ECGs | - | not checked | [S] |

Three consequences [A]:

1. A first ECG model costs weeks. The team can show a working demo to partners within Stage 0.
2. Because everyone can do this, **raw ECG data and base models give no advantage**. The scarce
   asset is the ECG linked to an outcome, from the population where the product is sold.
3. The public sets have clear licences, which the team's ultrasound data lacks. A model built only
   on them has a clean rights file. Licence texts still need one legal reading (share-alike terms;
   weights trained on restricted data).

## 7. Regions, and how to use the differences

Full detail and links: [note 03](market-strategy-ecg-ai-notes/03-ecg-regions-regulation-payment.md).
General device rules per region are in Table 4 of the ultrasound study (regions compared on
regulation, payment and buyer strength); Table 6 adds what is specific to ECG.

Table 6. Regions compared for ECG AI, with the use the team can make of each (last column [A]).

| Region | Payment for ECG AI | Demand and local field | Use for the team |
|---|---|---|---|
| United States | $128.90 per AI reading in hospital outpatient care [P]; monthly remote-monitoring fees [S]; chronic-care pilot for US-based makers only [P] | Highest prices; about 48 cleared ECG AI products [S] | **Earn later**, through a hospital partner or a machine maker's platform. Not first |
| Japan | No payment listing confirmed [S] | ECG is part of mandatory yearly worker checks from age 35 [S]; the same centres scan the abdomen | **Best market for the two-test product**, with a Japanese maker or check-up chain |
| South Korea | Patient-paid use through a new-technology designation [S]; few insured AI devices | Densest ECG AI field in Asia; vendors export to the Gulf | **Find device partners; copy the export pattern**; do not make it the home market |
| China | Settled inside the exam fee, no separate charge; reports conflict [S] | County ECG networks; local leader with top-class certificate [S] | **Only through machine makers' export models** |
| India | About $0.6 per AI-read test [S]; state heart-attack networks buy reading | About 5 heart specialists per million people, against a European median of 95 [S] | **Data and study partner**; test bed for the printed-ECG reader; low-price volume |
| Southeast Asia | Providers pay | Malaysia's ministry reviewed AI ECG for primary care in 2025; no local vendor found; Singapore to Malaysia reliance in full operation [S] | **Least occupied region found**, next to the assumed Singapore base |
| Gulf states | Hospital groups and government | Two Korean ECG vendors signed with UAE hospital groups in 2026 [S] | **Early high-price market** once a home approval and a European mark exist |
| Europe | Remote-monitoring pay unsettled in Germany, listed in France [S] | Class IIa precedent; grants up to €40M for one firm [S] | Grants if a European partner leads. Not first |
| Brazil | Public network reads ECGs itself, about 3,000 a day [S] | Builds its own AI | Open data source; market later |

**Seven ways to use the differences** [A]:

1. **Learn where records are linked and studies are cheap; earn where the reading is paid.** ECG
   labels come from linked records. A hospital or check-up chain in India or Southeast Asia can
   supply them at low cost; the US and the Gulf pay the highest prices later.
2. **Sell two tests to one buyer where both happen in one visit.** Health-check centres in Japan,
   Korea, Taiwan, China and Southeast Asia record an ECG and scan the abdomen for the same person
   on the same day. One contract, one integration, one data-return clause.
3. **Sell to makers who build both machine types and lack AI for either.**
4. **Use paper-ECG regions for the image skill.** Where machines print on paper and no specialist is
   near, a phone photo is the input. This is an image problem, which the team knows.
5. **Follow the payment rule.** US: per reading, in hospitals, so the buyer is the hospital. China:
   no extra fee, so the buyer is the maker. Korea: the patient may pay, so the buyer is the clinic.
   India: cents per test, so the buyer is a programme or a chain.
6. **Chain approvals as in the ultrasound study.** One approval in the assumed base opens its
   reliance partners; the new US device type of 2026 gives later ECG models a shorter route.
7. **Follow the Korean export pattern to the Gulf**: home approval, European mark, then a hospital
   group as first foreign reference.

## 8. Options for ECG

Table 7. Seven ways to enter ECG AI, scored for this team (scores are my judgement [A]: ++ strong,
+ fair, - weak; "fit" means fit with the team's assets and the ultrasound plan).

| Option | Fit | Cost to first proof | Crowding | Grows own data | Main risk |
|---|---|---|---|---|---|
| 1. Two-test product for the same buyers (ECG pre-read next to the abdominal ultrasound assistant) | ++ | low | low (no such product seen in 50 searches) | ++ (pairs of ECG and ultrasound from one visit) | Buyers may not value the bundle; untested |
| 2. Reader for printed and photographed ECGs in regions with paper machines | + | low | medium (three funded vendors) | + | Rich-market leader moves down; local approvals needed per country |
| 3. Algorithms for ECG device makers (patches, low-cost machines, chips) | + | medium | high | + if contracts return data | Low price per unit; seat taken for rhythm reading |
| 4. Hidden heart disease from the 12-lead ECG, own regulated product | - today, + with a hospital partner | high | high in the US, low for Asian populations | ++ | Needs linked records the team does not have |
| 5. Remote monitoring service with own patch | - | very high | high | + | Hardware, logistics, payer contracts |
| 6. Consumer wearable features | - | high | very high | - | Large brands own the device |
| 7. Leave ultrasound and move fully to ECG | - | high | as for options 3 to 6 | - | Gives up the only asset the team owns |

## 9. Recommendation

**Keep ultrasound as the core. Buy a small ECG option now (options 1 and 2 of Table 7). Open
options 3 and 4 only when a partner appears. Do not start 5, 6 or 7.**

Why [A]:

- **Focus.** Two people cannot run two product lines. The ultrasound study's stop rule already asks
  for a paid pilot by month 9. ECG must not delay it.
- **Edge.** Option 1 rides on the abdominal product and its buyers. Option 2 rides on image skills.
  Options 3 to 6 meet funded specialists on their own ground.
- **Cost.** With open data and models the option costs about 4 person-weeks and almost no cash.
- **Hedge.** If the rights audit of the ultrasound data goes badly, an ECG model on public data with
  clear licences is the only product the team could ship without new data collection.
- **Regulatory learning.** An ECG model can be validated on stored linked records, with no new
  scanning. It may give the cheaper first approval, and the quality system then serves ultrasound.

**The combined product, if the option is taken up** [A]: a pre-read for clinics and health-check
centres that covers the abdomen scan (organ check, liver fat grade, kidney and gallbladder flags, as
in the ultrasound study) and the ECG (rhythm pre-read; reader for printed ECGs; later one
hidden-disease flag validated locally). Fatty liver, kidney disease and heart disease are linked
conditions that payers now group together (the US chronic-care pilot names "cardio-kidney-metabolic"
areas [P]). A report that covers liver, kidney and heart from two routine tests is a position that
neither ECG vendors nor ultrasound vendors hold today, as far as 50 searches show. Whether buyers
want it is unknown and is the first thing to test.

**What the ECG option is, concretely** (Stage 0 of Table 8):

1. **A technical spike of about 4 person-weeks.** Tune one MIT-licensed open model on the CC BY 4.0
   sets; test on a set from another country, split by patient; build a reader for printed ECGs with
   the free image generator. Output: an internal benchmark and a demo, no product.
2. **ECG questions in the interviews already planned** (15 to 20 with device makers and clinic
   chains, Stage 0 of the ultrasound study's plan). No extra interviews.
3. **A partner shortlist**: five hospitals or check-up chains with linked ECG and outcome records,
   five makers of ECG devices without own AI, in the regions of Table 6.
4. **One legal reading** of the three dataset licences and the two model licences.

## 10. Staged plan

Table 8. Stages for both signals. The ultrasound column repeats Table 6 of the ultrasound study
(stages from foundations to scale) in short; the ECG columns are new (costs are my estimates [A],
excluding salaries already paid).

| Stage | Months | Ultrasound, unchanged | ECG addition | Gate to pass for ECG | Extra cost for ECG [A] |
|---|---|---|---|---|---|
| 0. Foundations | 0 to 3 | Rights audit; 15 to 20 interviews; benchmark against an open model; choose entity and first regulator | The four items of Section 9: spike, interview questions, partner shortlist, licence reading. At most 15% of team time | One of: a buyer asks for ECG in a paid pilot; a partner offers linked ECG records under contract | under $5k |
| 1. Proof with partners | 3 to 9 | Software kit for organ check and fat grade, marked "research use"; two paid pilots; start the quality system | Gate passed: ECG pre-read and printed-ECG reader in the same kit for the same partner; the data-return clause covers both tests of one visit. At most 25% of team time. Gate not passed: no ECG work beyond one day a month | Paid ECG use by one partner, or signed access to linked records (my threshold: 50,000 ECGs with an outcome) | $20k to $60k |
| 2. First regulated product | 9 to 18 | Multi-site study; first approval in the base country or under a maker's approval | Decide which test leads the first approval (rule below). One study on stored linked records for the ECG claim | An approval that covers at least one test; one quality system for both | $150k to $400k if ECG leads |
| 3. Anchor approval and reliance | 18 to 36 | US 510(k) or European mark; reliance markets; kidney and gallbladder flags | Second test on the same quality system; combined liver, kidney and heart report; US through a hospital partner or a maker's platform | Repeat revenue from both tests | $0.5M to $1.5M |
| 4. Scale or exit | 36+ | Own sales in 2 to 3 regions, or sale to a machine maker | Buyers for ECG assets: machine makers, monitoring firms, health-data firms | Decision by the owners | by plan |

**Rule for the lead test at month 9** [A]: ECG leads the first approval if two of three hold: a
partner holds linked records for a study on stored data; the rights audit of the ultrasound data is
unfinished or clears less than half; the paying pilot partner asks for ECG first. Otherwise
ultrasound leads.

**Stop rules** [A]: no gate condition at month 3: hold ECG at one day a month. None at month 9:
close ECG as a product line and keep the demo. At the lean level ECG never takes more than 25% of
team time. The stop rules of the ultrasound study stay in force.

Figure 1. Decision flow for the ECG option from month 0 to month 18 (text diagram; gates as in
Table 8).

```
Month 0   Stage 0: spike (4 person-weeks) + ECG questions in planned interviews + partner shortlist
             |
Month 3   Gate: does a buyer ask for ECG in a paid pilot, or does a partner offer linked records?
             |-- yes --> Stage 1: ECG in the same kit, same partner (at most 25% of team time)
             |-- no  --> hold ECG (1 day a month) ---------------------------+
             |                                                               |
Month 9   Gate: paid ECG use, or signed access to linked records?  <---------+
             |-- yes --> choose the lead test for the first approval (rule of Section 10)
             |              |-- ECG leads --------> study on stored linked records --> first approval
             |              |-- ultrasound leads --> multi-site scan study ----------> first approval
             |-- no  --> close ECG as a product line; keep the demo; ultrasound plan continues
Month 18  One quality system; the second test follows on it (Stage 3)
```

## 11. Scenarios

Table 9. What to do in ECG at three investment levels (amounts for the next 24 months, both signals
together, as in Table 7 of the ultrasound study; results are my estimates [A]).

| Level | Budget | ECG: do | ECG: do not | Realistic result at 24 months |
|---|---|---|---|---|
| Lean | under $0.3M | The option of Section 9; at most one ECG pilot, bundled with the ultrasound pilot of the same partner; grants | Own ECG filing; own device; a second sales effort | Ultrasound pilot revenue; an ECG demo proven with one partner or closed |
| Medium | $1M to $3M | One first approval, test chosen at month 9; one linked-record study with a partner; printed-ECG reader approved in one country | Approvals for both tests at once; the US | One approved product; the second test in study; paired data growing |
| High | $8M to $20M | Both tests in parallel; a paired-data programme at 2 to 3 sites (ECG, heart ultrasound, abdomen scan, lab values); US filing on the existing device types; consider buying a small ECG algorithm or device firm | An own patch service; an own base model from scratch | Two approved tests, the combined report, multi-region revenue |

Table 10. What decides most in ECG: which partner is found (my reading [A]).

| Partner found | ECG scope | First market | Lead option of Table 7 |
|---|---|---|---|
| None | Demo only | none | Options 1 and 2 as demo |
| Clinic or check-up chain already in the ultrasound pilot | Two-test pre-read; paired data returned | The chain's country | Option 1 |
| Maker of ECG devices without own AI | Algorithm under the maker's approval; data-return clause | The maker's export markets | Option 3 |
| Hospital with linked ECG and outcome records | One hidden-disease flag validated in the local population | That country, then reliance markets | Option 4 |
| Hospital and maker | A full ECG line next to ultrasound | Two regions | Options 1, 3 and 4 |

Table 11. Where to incorporate or cooperate, by what each place adds for ECG (to be read with
Table 8 of the ultrasound study, which gives the general case per base; tax and company law were
not researched; my reading [A]).

| Base or partner country | Adds for ECG | Limits | Fits when |
|---|---|---|---|
| Singapore (assumed base) | Reliance with Malaysia in full operation [S]; state support for health-technology firms [M]; no local ECG AI vendor found | Small home market; an India-focused rival is registered there | Default; Southeast Asian chains as first customers |
| South Korea | Device partners (patch, monitor, watch); a route for patient-paid use [S]; proven export path to the Gulf | Strongest local competition in Asia | A Korean maker wants an abdomen or two-test partner |
| Japan | Mandatory checks with ECG and abdomen scan in one centre [S] | Local partner needed; payment listing unconfirmed | A Japanese maker or check-up chain signs |
| India | Linked records and studies at low cost; public heart-attack networks | Very low price; local evaluation required; strong local leader | Data and study base next to a sales base elsewhere |
| United States | The only insurer payment for the reading [P]; the chronic-care pilot (US-based makers only) [P] | Highest cost; most crowded | High-investment scenario, or a US hospital partner appears |
| European Union | Grants (one ECG firm received more than €40M [S]); class IIa precedent | Slow certification; unsettled monitoring pay | A European clinical partner leads and applies for the grant |
| Gulf (UAE, Saudi Arabia) | Hospital groups that sign with small Asian vendors [S] | Needs an approval from elsewhere first | Second entity for sales |
| China | Makers of ECG machines and patches as buyers | No separate fee; top device class; local leader | Only as supplier to makers' export models |
| The team's present country | No set-up cost; existing contacts | Depends on the country | Always the development base |

## 12. Risks and what would change the plan

- **ECG distracts from the ultrasound pilot.** The caps (15% and 25% of team time) and the stop
  rules of Section 10 exist for this. If the pilot slips, cut ECG first.
- **The bundle is not wanted.** Test it in the Stage 0 interviews before any integration work. If no
  buyer names it, keep only the printed-ECG reader as a demo.
- **Open models make everyone equal.** Then the value sits in linked records, local approvals and
  the channel, which the plan already targets.
- **Flags without action.** The UK trial shows low use and many false alarms. Design the product as
  a pre-read inside the visit, with a clear next step (for example, a heart ultrasound referral).
- **Licence traps.** Weights trained on restricted data; share-alike terms. One legal reading
  before any product use.
- **Signals differ between devices.** A model trained on hospital 12-lead ECGs does not transfer to
  a watch or patch without work. Keep the first claim on the 12-lead ECG.
- **A large brand covers the same ground.** Machine makers already open platforms for others'
  algorithms. Treat them as channels, and keep the regional approvals as the defence.
- **What would raise ECG from option to second core**: a signed partner with linked records; a
  maker asking for ECG first; a failed rights audit of the ultrasound data; a medium or high budget.
- **What would end the ECG option**: no partner interest in 15 to 20 interviews; the ultrasound
  pilot needing all hands.

## 13. Questions for the user

1. **Take the ECG option as sized here?** About 4 person-weeks in the first 3 months, gate at
   month 3, caps as in Section 10. Recommendation: yes. Why: low cost; it hedges the rights risk;
   it widens the offer to the buyers already on the interview list. Best alternative: no ECG work
   until the ultrasound pilot is signed; it wins if the rights audit and the interviews already fill
   both people's time. Cost to reverse: low, stop the spike.
2. **Which partner to look for first?** Recommendation: a clinic or check-up chain from the
   ultrasound interview list, because one partner then serves both tests. Best alternative: a maker
   of ECG devices; it wins if a maker in the interviews asks for ECG unprompted. Cost to reverse: low.
3. **Still open from the ultrasound study**: who fills the rights register for the 20 largest
   datasources. It now also sets the weight of ECG (point 7 of the summary).

## 14. Limits of this study

- Most market facts are [S]: summaries of pages I did not open. Eight facts are [P]: the three
  dataset licences and sizes, the two model licences, the restricted-data listing, the US payment
  rate, and the US pilot's areas.
- No paid market report was read. Market-size figures come from vendors of such reports.
- Costs, time shares, thresholds, scores and scenario results are my estimates [A].
- Not researched: tax and company law; data-protection law per country; prices of competing ECG
  products outside India; Africa, Australia, Canada, Taiwan; a count of ECG AI clearances from the
  US regulator's own database.
- The statement that no vendor sells an ECG and abdominal ultrasound product together rests on
  50 searches. It is not proof.
- Reports on Chinese insurance payment for AI in 2026 conflict; the official notice was not read.
- The body-area grouping of labels in note 01 is mine and was not checked by a doctor.
