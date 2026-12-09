# 2026-12-09

Count of liver ultrasound figures with a hepatitis or a normal-liver indication in open-access papers,
from legend text only. Journal of [TASK-448.01](../../../backlog/tasks/task-448.01%20-%20Epic-4-count-liver-ultrasound-figures-with-a-hepatitis-or-a-normal-liver-indication-in-open-access-papers-from-legend-text-only-with-each-articles-licence-epic-5-hepatitis-test-request.md) (epic 4, public ultrasound datasets;
subtask of [TASK-448](../../../backlog/tasks/task-448%20-%20Epic-4-images-from-public-papers-tracking-task-for-using-figures-of-open-access-papers-as-a-source-of-public-ultrasound-images-first-use-epic-5-hepatitis-test-benchmark.md), the tracking task for images from public papers). It serves research epic 5 (liver
hepatitis; mission [DEC-139](../../decisions/DEC-139-epic5-mission-liver-hepatitis.md)), which asks for a public
test benchmark of about 250 to 300 liver B-mode images with a hepatitis indication and at least as many without.
Written by the infra agent (dev01). Exploratory; not a decision.

**Trust level.** Every number below was counted by script on 2026-12-09 from figure legend text in Europe PMC
full-text XML (open-access articles). No figure image was downloaded, opened, rendered or described. The per-figure
list stays in the session scratch area. Classification is by word rules; it was hand-checked by reading legends
(Section 4). The corpus is a sample, not all candidates (Section 2).

## 1. Verdict for epic 5

1. Not reachable by this route. In the 423 articles read (4 queries, Section 2), 1,907 figure legends gave 1
   correct liver B-mode figure with a hepatitis indication (chronic hepatitis C), against a need of 250 to 300.
2. The only correct figure came from the caption query (Q1), not from the random sample. The random sample of 150
   of the 1,837 title/abstract articles not read (Q4) gave 0 correct figures (1 flagged, a plot, false). Scaled to
   the 1,837, the estimate is 0 and the exact (Garwood) Poisson 95% upper bound is 3.69 x 1,837 / 150 = 45 figures,
   counting at most one qualifying figure per article. This excludes the Q1 figure. Even 45 is far below 250. Exploratory.
3. Negatives are scarce too: 4 clear normal-liver B-mode figures by script, about 10 by a hand-corrected estimate.
4. Main biases: legend words miss figures whose hepatitis is named only in the case text; authors choose typical
   cases; most hepatitis ultrasound figures are elastography or study plots, not B-mode images.
5. The 556 articles of the 2026-12-02 search (Table 2 row 6 of that note: open-access articles whose figure legends
   hold "hepatitis" and an ultrasound word) are an article count with both words anywhere in the legends; per
   figure the same words together in one legend give far fewer (Table 3).

## 2. Method and queries

Europe PMC REST API [1]: search (`resultType=lite`, cursor paging) and `/rest/{PMCID}/fullTextXML`; 6 parallel requests, no
personal data in the User-Agent. `<fig>` elements parsed with Python `xml.etree`; licence from the `<license>`
element (Creative Commons URL or text). Queries (all with `OPEN_ACCESS:y`; `US` = ultrasound OR ultrasonography OR
sonography OR sonographic OR ultrasonographic OR elastography OR Doppler OR sonogram):

- Q1 `CAPTION:(hepatitis AND (US)) AND OPEN_ACCESS:y`: 110 articles (109 with a PMCID).
- Q2 `CAPTION:(("normal liver" OR "healthy liver" OR "normal hepatic" OR "normal liver parenchyma") AND (US))
  AND OPEN_ACCESS:y`: 33 articles.
- Q3 `TITLE_ABS:(("normal liver" OR "healthy liver") AND (US)) AND OPEN_ACCESS:y`: 221 articles.
- Q4 `TITLE_ABS:(hepatitis AND (US)) AND OPEN_ACCESS:y`: 1,888 articles. Only a random sample of 150 of the 1,837 not found by Q1 to Q3 (seed 448) was requested.

The query of the 556 in [the 2026-12-02 note](2026-12-02-hepatitis-ultrasound-public-search-claude.md) (its Table 2
row 6, the row of figures of open-access papers) is not written there; the `CAPTION:` form reproduces only 110. Two-term `CAPTION:a AND CAPTION:b` returned 0, so
the grouped form was used. The index field covers part of the legends: among articles read, the Q4-only group (131 with
figures, 435 legends) held 19 legends with "hepatitis" and an ultrasound word (4.4 per 100 legends), against 4 in
the 76 Q1-only articles (493 legends, 0.8 per 100). The server was slow (5 to 12 articles per minute), which is why
only a sample of Q4 was requested.

Table 1. Flow of articles from the four queries to the 423 read. Overlaps are by PMCID.

| Step | Articles |
|---|---|
| Q1 results with a PMCID (110 results, 1 without) | 109 |
| Q2 results: 33, of which 19 also in Q1; new | 14 |
| Q3 results with a PMCID (221 results, 1 without; none in Q1 or Q2) | 220 |
| Q4 results with a PMCID (1,864 of 1,888); 1,837 not in Q1 to Q3; random sample requested (seed 448) | 150 |
| Requested | 493 |
| Plus 16 more Q4 articles fetched in an earlier run (PMCID order) before the request order was fixed | 509 |
| XML not retrieved after 4 tries | 8 |
| XML read but no figure legend | 78 |
| Articles with figures read | 423 |

Q2 read 26 of its 33 and Q3 189 of its 221 because the rest were without a PMCID, failed to download or had no
`<fig>` legend (letters, reviews and papers whose figures sit in tables); the split per group was not kept.

Legend rules (words, case-insensitive): ultrasound word present (ultrasound, sonogra*, B-mode, elastograph*, shear
wave, Doppler, CEUS, FibroScan, `US` as a whole word); "ultrasound-guided" and magnetic resonance elastography
removed first; liver word present; an image word present (image, scan, view, findings, echogenic ...); not a
flowchart, algorithm, plot or schematic; not animal (sheep, rat, mouse, rabbit ...). Hepatitis: the word in the
legend, not negated; kind by word (B, C, autoimmune, alcoholic, steatohepatitis, other virus, acute or chronic).
Image kind: elastography, Doppler or contrast words, otherwise "B-mode only" (a generic "ultrasound" with none of
the three words). Normal liver: phrases such as "normal liver", "healthy liver"; "strict" means no disease word in
the legend. Panels: letters (A) to (H) when stated.

## 3. Counts

Table 2. Open-access licence of the 423 articles with figures read (counted by script from the `<license>`
element). "Other or unclear" holds articles without a Creative Commons URL in the element.

| Licence | Articles |
|---|---|
| CC BY | 254 |
| CC BY-NC (with ND or SA variants) | 158 |
| CC0 | 3 |
| Other or unclear | 8 |

Table 3. Figures and articles by legend content, counted by script (n = 1,907 legends, 423 articles).
"Liver ultrasound figure" = ultrasound word, liver word, image word, not a plot or flow chart, not animal.

| Group | Figures | Articles |
|---|---|---|
| Legends with "hepatitis" and an ultrasound word (any) | 27 | 21 |
| Liver ultrasound figures | 115 | 74 |
| of these with "hepatitis" | 2 | 2 |
| of these, hepatitis, B-mode only | 1 | 1 |
| of these, hepatitis, elastography word | 1 | 1 |
| of these, hepatitis, Doppler or contrast | 0 | 0 |
| Liver ultrasound figures with a normal-liver phrase, no hepatitis | 16 | 15 |
| of these, strict (no disease word), B-mode only | 4 | 4 |

Hepatitis kinds among the 2 hepatitis figures (a figure may have several): viral B 1, viral C 1, acute or chronic 1.

Table 4. The same, by licence of the article (script counts). Panels counted: letters (A) to (H) stated in the legend,
else 1 per figure; hepatitis figures 3 (1 + 2), strict normal figures 4 (1 each).

| Group | CC BY | CC BY-NC | CC0 or other |
|---|---|---|---|
| Hepatitis, liver ultrasound figure: figures (articles) | 2 (2) | 0 | 0 |
| Hepatitis, B-mode only: figures | 1 | 0 | 0 |
| Normal liver, any phrase: figures (articles) | 13 (12) | 3 (3) | 0 |
| Normal liver, strict, B-mode only: figures | 3 | 1 | 0 |

Table 5. Legends with "hepatitis" and an ultrasound word, by query group (script counts). Q1 to Q3 rows count any
article in that query (the three overlap); the Q4 row counts articles found by Q4 only, 15 of them from the earlier
run. Rows do not add to 423.

| Group | Articles read | Legends | With both words | Liver ultrasound figure with hepatitis |
|---|---|---|---|---|
| Q1 caption, hepatitis | 91 | 647 | 4 | 1 |
| Q2 caption, normal liver | 26 | 240 | 0 | 0 |
| Q3 title/abstract, normal liver | 189 | 738 | 4 | 0 |
| Q4 only (random sample and earlier run) | 131 | 435 | 19 | 1 (a plot, false) |

## 4. How the classification was checked

Two hand checks, by reading legend text only. Round 1 (initial rules): 60 legends. Round 2 (final rules, the
counts above): 67 legends (plan said 50; round 1 read 60), made of all 27 legends with "hepatitis" and an ultrasound word, 22
normal-liver candidates (10 flagged and 12 unflagged, the first 22 of 33 candidates at that time), 12 random liver
ultrasound figures and 6 random liver-word ultrasound legends not flagged (no overlap between the groups). The
normal-liver rates below come from reading all 16 flagged and all 18 unflagged candidates of the final rules
(34 legends), which include the 22 of the sample. Intervals are Wilson 95% intervals, computed by script.

- Hepatitis figure flag (final rules): flagged 2, correct 1 (chronic hepatitis C, grey-scale US); the other was a
  statistics plot of elastography factors (false positive). Of the 25 unflagged hepatitis legends, none was a real
  ultrasound image (study flow charts, ROC curves, algorithms, a protocol title). Error: 1 of 27 hepatitis-and-
  ultrasound legends (3.7%, Wilson 95% 0.7 to 18.3%), 1 of 67 overall (1.5%, 0.3 to 8.0%). Precision 1 of 2 (50%,
  9.5 to 90.5%).
- Normal-liver flag: 16 flagged by script, 8 correct (4 strict, 4 with a normal-liver panel next to disease panels,
  2 of them weak); 8 false (plots, a mechanism diagram, a nodule that was normal tissue). Precision 8 of 16 = 50% (28.0 to 72.0%).
  Missed in 18 unflagged candidates: 4 (one NAFLD comparison with normal B-mode panel, one glycogen-storage
  figure with a normal panel, 2 elastography figures of healthy liver); 4 more were animal figures, left out by
  rule.
- Round 1 found 5 rule faults (flow charts, magnetic resonance elastography, a typo "porta hepatitis",
  animals, missing image word); fixed before round 2. Round 2 numbers are not independent of the faults found
  in round 1 (same legends).
- Hand-corrected counts: hepatitis liver B-mode figure 1 (1 article, CC BY); normal-liver B-mode figures about 10
  (4 strict, 4 mixed, 2 missed), in 423 articles. "About 10" is a hand-corrected estimate, not a script count. The
  image kind of the 4 mixed figures was judged from legend words only (B-mode or "ultrasonography", an ultrasonic
  image; two are weak: the liver is called normal beside a gallbladder or ascites finding), and one of the 2
  missed figures is elastography by its legend words. Read legends, not images.

Limits: legend-only, so a hepatitis diagnosis stated in the case text is not seen; the one hepatitis figure shows
original and AI post-processed images of the same examination, so it is a figure of an image-enhancement paper.

## 5. Sample of articles (PMCID only)

Hepatitis liver ultrasound figures: PMC13123951 (hepatitis C, B-mode, CC BY). Strict normal-liver B-mode figures:
PMC10032238, PMC3506494, PMC5639892, PMC9511699.

## 6. Verdict and biases (for acceptance check 3 of TASK-448.01)

Open-access figures cannot give about 250 to 300 hepatitis positives with their legends alone: 1 of 1,907 legends
read, 0 expected over the unread Q4 candidates, 45 at the exact Poisson upper bound (Section 1). Negatives of strict normal liver are
also in the tens at best. Biases: typical cases; text and arrows burnt into figures; processed images; elastography
and plots dominate; hepatitis stated outside the legend is missed; licences are mostly CC BY (254 of 423) and CC
BY-NC (158), so licence is not the limit, count is. Open points of TASK-448 (storage rule, licences, cutting
panels, bias in reporting) need no decision for epic 5's benchmark unless the user wants the few images for another
use.

## Sources

Each entry: its number within the group, then in bold the number cited in the text.

1. **[1]** Europe PMC REST API, https://europepmc.org/RestfulWebService (queried 2026-12-09).
