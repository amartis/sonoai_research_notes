# Note 05: country data, liver disease burden, and the "earn and learn" ranking of 20 countries

Part of version 2 of the [market and strategy study](../market-strategy-ultrasound-ai-study-v2.md)
(ultrasound AI market, staged plan from dataset to sales), written 2026-12-01 by Claude (Fable 5.2).

Evidence marks, as in the study: **[P]** primary data or document read by me; **[S]** web-search
summary of the linked page, page not opened by me; **[A]** my assumption. The ranking in Section 4
is a structured judgement: its inputs are partly data [P] and partly scores I set by stated rules
[A]. It orders options; it does not predict revenue.

## 1. Sources

- **World Bank open data** (data service last updated 2026-11-11), most recent value per country:
  population, current health spending per person, out-of-pocket share of health spending, diabetes
  prevalence at age 20 to 79 [P] ([World Bank data](https://data.worldbank.org/indicator/SH.XPD.CHEX.PC.CD)).
- **Liver cancer**: the cancer agency of the World Health Organization, GLOBOCAN. Country rates for
  2022 as listed by the World Cancer Research Fund [P]
  ([liver cancer statistics page](https://www.wcrf.org/preventing-cancer/cancer-statistics/liver-cancer-statistics/));
  world and continent totals from the agency's newer fact sheet, edition "GLOBOCAN 2024" [P]
  ([fact sheet](https://gco.iarc.who.int/media/globocan/factsheets/cancers/11-liver-and-intrahepatic-bile-ducts-fact-sheet.pdf)).
- **Fatty liver (MASLD)**: prevalence by world region from the meta-analysis of Younossi and
  colleagues, Hepatology 2023 [S] ([PubMed 36517002](https://pubmed.ncbi.nlm.nih.gov/36517002/)).
- **Hepatitis B**: World Health Organization reports of 2024 and 2026 [S]
  ([2024 report](https://www.who.int/publications/i/item/9789240091672)).

## 2. The data

Table 1. Size, health spending and liver-related disease burden of 20 countries (most recent year
per indicator, 2022 to 2025; "n/a" = not in the source lists I read).

| Country | Population, millions | Health spending per person, US$ | Paid out of pocket, % | Diabetes, % of adults | Liver cancer, new cases per 100,000 (age-standardised, 2022) | Fatty liver in the region, % of adults |
|---|---:|---:|---:|---:|---:|---:|
| United States | 342 | 13,473 | 10.9 | 13.7 | 6.8 | 31.2 |
| Japan | 123 | 3,638 | 12.2 | 8.1 | 9.2 | 28.0 |
| South Korea | 52 | 3,137 | 33.7 | 9.6 | 13.7 | 28.0 |
| China | 1,407 | 763 | 32.2 | 11.9 | 15.0 | 29.7 |
| Singapore | 6 | 3,922 | 25.4 | 11.4 | n/a | 28.0 |
| Malaysia | 36 | 450 | 37.1 | 21.1 | n/a | 33.1 |
| Thailand | 72 | 327 | 9.9 | 10.2 | 22.7 | 33.1 |
| Vietnam | 102 | 197 | 39.2 | 3.4 | 20.2 | 33.1 |
| Indonesia | 286 | 132 | 31.1 | 11.3 | 8.0 | 33.1 |
| Philippines | 117 | 194 | 44.4 | 7.5 | n/a | 33.1 |
| India | 1,464 | 85 | 43.9 | 10.5 | 2.7 | 33.8 |
| Saudi Arabia | 37 | 1,825 | 14.1 | 23.1 | n/a | 36.5 |
| United Arab Emirates | 12 | 2,402 | 9.7 | 20.7 | n/a | 36.5 |
| Egypt | 118 | 141 | 57.2 | 22.4 | 32.0 | 36.5 |
| Turkey | 86 | 548 | 19.0 | 16.5 | n/a | 36.5 |
| Brazil | 213 | 1,010 | 26.2 | 10.6 | n/a | 44.4 |
| Mexico | 132 | 761 | 41.2 | 16.4 | n/a | 44.4 |
| Germany | 83 | 6,849 | 10.7 | 7.8 | n/a | 25.1 |
| United Kingdom | 69 | 5,860 | 14.6 | 7.4 | n/a | 25.1 |
| Australia | 28 | 6,980 | n/a | 7.4 | n/a | n/a |

Reading of the raw data:

- **Spending per person differs by a factor of 159** between the United States ($13,473) and India
  ($85). Japan, South Korea and Singapore spend $3,100 to $3,900; the Gulf states $1,800 to $2,400;
  Southeast Asia $130 to $450.
- **Where patients pay themselves** (India 43.9%, Philippines 44.4%, Vietnam 39.2%, Egypt 57.2%), a
  price per exam must be very low, and the buyer is the clinic.

## 3. Liver disease burden: where the need is

- **Liver cancer is an Asian disease by numbers.** 843,045 new cases and 732,489 deaths worldwide
  in the newest edition; Asia has 591,519 of the cases, 70.2% [P].
- **By rate** (2022, per 100,000, age-standardised): Mongolia 96.1, Egypt 32.0, Cambodia 25.1,
  Laos 24.9, Thailand 22.7, Vietnam 20.2; world 8.6 [P]. **By count**: China 367,657, United States
  43,492, Japan 41,388, India 38,703, Egypt 27,946, Thailand 27,936, Vietnam 24,502, Indonesia
  23,805, South Korea 14,791 [P].
- **Ultrasound is the standard check for people at risk, and it misses early cancers.** A
  meta-analysis found that ultrasound alone detected early-stage liver cancer with 47% sensitivity
  (95% CI 33 to 61), and 63% with a blood test added (Tzartzeva and colleagues, Gastroenterology
  2018) [S] ([PMC6871653](https://pmc.ncbi.nlm.nih.gov/articles/PMC6871653)).
- **Hepatitis B**: 254 million people lived with chronic infection in 2022; 13% were diagnosed and
  about 3% treated. The 2026 report estimates 240 million for 2024 [S].
- **Fatty liver**: 30.1% of adults worldwide (95% CI 27.9 to 32.3), rising from 25.3% (1990 to
  2006) to 38.0% (2016 to 2019); by region from 25.1% (Western Europe) to 44.4% (Latin America,
  from only 3 studies) [S].
- **Drugs now exist, which raises demand for finding patients.** Resmetirom was approved in the
  United States in March 2024; semaglutide (Wegovy) received accelerated approval for the same
  disease on 15 August 2025 [S]
  ([FDA notice](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-treatment-serious-liver-disease-known-mash)).
  Resmetirom sold $958.4 million in 2025, with more than 36,250 patients on it at year end [S]
  ([company results](https://ir.madrigalpharma.com/node/17211)).
- **A limit that matters for claims.** The drugs are for patients with liver scarring (fibrosis).
  Grading fat does not find scarring. One 2026 preprint found that AI on ordinary ultrasound images
  reached an AUROC of 0.67 for advanced scarring against 0.78 for stiffness-based methods
  ([arXiv 2609.04390](https://arxiv.org/pdf/2609.04390)); an older two-centre study reported 0.857
  for cirrhosis on outside data ([study page](https://pure.skku.edu/en/publications/deep-learning-with-ultrasonography-automated-classification-of-li/)) [S].
  So an image-only product can honestly flag fat and signs of cirrhosis and send the patient to a
  stiffness test; it cannot replace that test.

## 4. The ranking: where to earn and where to learn

**Idea.** A small vendor should not treat one country as both its data source and its profit
source. The "learn" score says where data and clinical evidence are easiest to build; the "earn"
score says where a sale pays.

**Scores, 1 (worst) to 5 (best), and their rules:**

| Score | Rule | Kind |
|---|---|---|
| Pay | Health spending per person: under $150 = 1; to $500 = 2; to $2,000 = 3; to $5,000 = 4; above = 5 | [P] data, [A] cut points |
| Size | Population: under 10 million = 1; to 50 = 2; to 120 = 3; to 400 = 4; above = 5 | [P] data, [A] cut points |
| Need | Mean of three sub-scores (2 to 5 each): regional fatty liver (cuts 26%, 31%, 35%), liver cancer rate (cuts 8, 12, 20; 2.5 when not listed), diabetes (cuts 8%, 12%, 18%) | [P], [S], [A] |
| Who pays for AI | 4 = a payment for AI exists (Japan); 3 = precedents or strong public buyers (United States, South Korea, Singapore, Gulf); 2 = provider budgets only; 1 = extra charge not allowed (China) | [S], [A] |
| Access | Effort for a small foreign vendor to get approval: 5 = Singapore; 4 = Malaysia, Thailand, Vietnam, Australia (reliance or quick routes); 3 = United States and others with a clear route; 2 = EU, Japan, South Korea, Turkey, Saudi Arabia (its reliance route excludes 510(k) clearances); 1 = China | [P], [S], [A]; see [note 08](08-approvals-reliance-data-law.md) |
| Channel | Fit of the sales channels: 5 = Japan (abdominal ultrasound in routine health checks); 4 = South Korea, China (as supplier to machine makers), Vietnam (yearly employer-paid checks), Thailand; 3 = most others; 2 = Western Europe, Australia | [S], [A] |
| Data | Ease of lawful data collection and transfer: 4 = India; 3 = most; 2 = Japan, South Korea, Germany, Gulf, Turkey; 1 = China | [S], [A]; see note 08 |

**Weights.** Earn = 0.30 pay + 0.20 who pays + 0.20 access + 0.20 channel + 0.10 size.
Learn = 0.30 need + 0.20 size + 0.25 data + 0.15 low study cost (6 minus pay) + 0.10 access.

**Stability check.** Each weight was multiplied by a random factor between 0.5 and 1.5, 4,000
times; the last two columns give the share of draws in which the country stays in the top five.

Table 2. Scores and results for 20 countries, ordered by earn score (computed by
[make_figures.py](../market-strategy-ultrasound-ai-figures/make_figures.py) from
[inputs.json](../market-strategy-ultrasound-ai-figures/inputs.json)).

| Country | Need | Pay | Size | Who pays for AI | Access | Channel | Data | Earn | Learn | In top 5 to earn | In top 5 to learn |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Japan | 3.0 | 4 | 4 | 4 | 2 | 5 | 2 | 3.80 | 2.70 | 100% | 0% |
| United States | 3.3 | 5 | 4 | 3 | 3 | 3 | 3 | 3.70 | 3.00 | 100% | 0% |
| Singapore | 2.8 | 4 | 1 | 3 | 5 | 3 | 3 | 3.50 | 2.60 | 98% | 0% |
| South Korea | 3.3 | 4 | 3 | 3 | 2 | 4 | 2 | 3.30 | 2.60 | 67% | 0% |
| Australia | 2.5 | 5 | 2 | 2 | 4 | 2 | 3 | 3.30 | 2.45 | 73% | 0% |
| United Arab Emirates | 4.2 | 4 | 2 | 3 | 3 | 3 | 2 | 3.20 | 2.75 | 25% | 0% |
| United Kingdom | 2.2 | 5 | 3 | 2 | 3 | 2 | 3 | 3.20 | 2.45 | 31% | 0% |
| Germany | 2.2 | 5 | 3 | 2 | 2 | 2 | 2 | 3.00 | 2.10 | 0% | 0% |
| Thailand | 4.0 | 2 | 3 | 2 | 4 | 4 | 3 | 2.90 | 3.55 | 5% | 99% |
| Vietnam | 3.7 | 2 | 3 | 2 | 4 | 4 | 3 | 2.90 | 3.45 | 1% | 52% |
| Brazil | 3.5 | 3 | 4 | 2 | 3 | 3 | 3 | 2.90 | 3.35 | 0% | 1% |
| Mexico | 3.8 | 3 | 4 | 2 | 3 | 3 | 3 | 2.90 | 3.45 | 0% | 49% |
| Saudi Arabia | 4.2 | 3 | 2 | 3 | 2 | 3 | 2 | 2.70 | 2.80 | 0% | 0% |
| China | 3.3 | 3 | 5 | 1 | 1 | 4 | 1 | 2.60 | 2.80 | 0% | 0% |
| Malaysia | 3.8 | 2 | 2 | 2 | 4 | 3 | 3 | 2.60 | 3.30 | 0% | 0% |
| Turkey | 3.8 | 3 | 3 | 2 | 2 | 3 | 2 | 2.60 | 2.90 | 0% | 0% |
| Philippines | 2.8 | 2 | 3 | 2 | 3 | 3 | 3 | 2.50 | 3.10 | 0% | 0% |
| India | 3.0 | 1 | 5 | 2 | 3 | 3 | 4 | 2.40 | 3.95 | 0% | 100% |
| Indonesia | 3.3 | 1 | 4 | 2 | 3 | 3 | 3 | 2.30 | 3.60 | 0% | 98% |
| Egypt | 5.0 | 1 | 3 | 2 | 3 | 3 | 3 | 2.20 | 3.90 | 0% | 100% |

![Scatter of 20 countries by learn score and earn score](../market-strategy-ultrasound-ai-figures/fig4-countries-earn-and-learn.svg)

Figure 1. Earn score against learn score for 20 countries (scores of Table 2; circle area follows
population; the grey lines mark the mean of the 20 countries).

**What the ranking says:**

1. **Earn**: Japan, the United States and Singapore stay in the top five under almost every
   weighting (98% to 100% of draws). South Korea and Australia follow (67% and 73%).
2. **Learn**: India, Egypt, Thailand and Indonesia stay in the top five (98% to 100%); Vietnam and
   Mexico share the fifth place (52% and 49%).
3. **Thailand and Vietnam are the only countries above average on both** (learn 3.55 and 3.45,
   earn 2.90 each). They are the natural first countries for a plan that needs customers and data
   at once.
4. **China scores low on both** for an outside vendor, in spite of its size: no extra charge for
   AI, the highest device class, and data that must stay in the country. The exception is selling
   to Chinese machine makers for their export models, which the ranking does not capture.

## 5. Limits

- Four of the eight scores are my judgement by rule, not measured data. A different judge would
  move single countries by a place or two; the stability check covers the weights, not the scores.
- Liver cancer rates were available for 10 of the 20 countries; the others were set to a neutral
  2.5. Regional fatty liver figures hide differences inside a region.
- The ranking ignores where the team is based and which contacts it has. One strong hospital or
  device-maker contact in a mid-ranked country is worth more than a top rank without contacts.
- Not covered: Mongolia, Cambodia and Laos (very high liver cancer rates, small markets), Africa
  south of the Sahara, Canada, Taiwan (not in the World Bank data).
