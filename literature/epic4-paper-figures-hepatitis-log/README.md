# Log of the open-access paper figure search for liver hepatitis and normal liver (TASK-448.01, 2026-12-09)

- Date: 2026-12-09. Built by Claude (Opus 5.5, epic 4 lead session) from the files of the agent
  infra-t448-figure-count, which ran TASK-448.01 (count liver figures with a hepatitis or normal-liver
  indication in open-access papers, from legend text only). [TASK-448](../../../backlog/tasks/task-448%20-%20Epic-4-images-from-public-papers-tracking-task-for-using-figures-of-open-access-papers-as-a-source-of-public-ultrasound-images-first-use-epic-5-hepatitis-test-benchmark.md) is the epic 4 tracking task for images
  from public papers; epic 4 is the public ultrasound datasets epic, epic 5 the liver hepatitis epic.
- Why: the user asked for a detailed log of what was fetched (papers, their metadata, figures and legends), to
  reuse in later research on collecting figures from papers and books.
- Result and method: see the [journal note of TASK-448.01](../../journal/2026/2026-12-09-epic4-paper-figures-hepatitis-count-dev01.md).
  In short: 1 liver B-mode figure with a hepatitis indication in 423 articles read; epic 5 needs 250 to 300.
- No image was downloaded, opened or described. Everything here comes from Europe PMC search results and the
  article XML text (figure legends, licence element).

## Files in this folder

| File | Rows | One row is | Main columns |
|---|---|---|---|
| `candidates.csv` (local only, not in git) | 2,206 | an article returned by any of the four queries | PMCID, PMID, DOI, year, journal, title, authors, queries that found it, status, licence, figure counts, links |
| `figures.csv` (local only, not in git) | 1,907 | a figure legend of an article read | PMCID, figure ID, label, licence, rule flags (liver ultrasound image, image kind, hepatitis and kind, normal-liver phrase, panels), note, figure link, legend text |
| [liver_ultrasound_figures.md](liver_ultrasound_figures.md) | 115 figures in 74 articles | a liver ultrasound figure (by rule), grouped by article | citation, licence, links, tags, legend |

*Table 1. The three log files. Legends of the 8 articles with an unclear licence are not copied; their links are.*

The `status` column of candidates.csv: `read, figures` 423; `XML read, no figure legend` 78;
`requested, XML not retrieved` 8; `not requested (Q4 not sampled)` 1,671; `no PMCID` 26 (cannot be fetched
as full text). Links: `article_url` and `figure_url` go to the PMC page of the article or figure
(pmc.ncbi.nlm.nih.gov, one figure link checked, HTTP 200, 2026-12-09); `doi_url` to the publisher.

The rule flags in figures.csv are the script's, not a person's. Hand checks of the legends (journal note,
section 4) found the hepatitis flag right in 1 of 2 flagged figures and the normal-liver flag right in 8 of
16. The `note` column names the 6 figures the journal note discusses one by one: the 1 correct hepatitis figure,
the 1 false positive, and the 4 strict normal-liver B-mode figures.

## What was searched

Europe PMC REST API (`/search`, `resultType=lite`; `/{PMCID}/fullTextXML`), open-access articles only. `US`
below stands for: ultrasound OR ultrasonography OR sonography OR sonographic OR ultrasonographic OR
elastography OR Doppler OR sonogram.

| Query | Text | Articles found | Articles read with figures |
|---|---|---|---|
| Q1 | `CAPTION:(hepatitis AND (US)) AND OPEN_ACCESS:y` | 110 | 91 |
| Q2 | `CAPTION:(("normal liver" OR "healthy liver" OR "normal hepatic" OR "normal liver parenchyma") AND (US)) AND OPEN_ACCESS:y` | 33 | 26 |
| Q3 | `TITLE_ABS:(("normal liver" OR "healthy liver") AND (US)) AND OPEN_ACCESS:y` | 221 | 189 |
| Q4 | `TITLE_ABS:(hepatitis AND (US)) AND OPEN_ACCESS:y` | 1,888 | 131 found only by Q4 (random sample of 150 requested, seed 448, plus 16 from an earlier run) |

*Table 2. The four Europe PMC queries, run 2026-12-09. Queries overlap, so the last column does not add to 423;
the flow from queries to articles is Table 1 of the journal note.*

What the 423 articles read are, in counts:
- **Publication years:** 2005 to 2009: 5; 2010 to 2014: 28; 2015 to 2019: 86; 2020 to 2024: 201; 2025 to 2026: 103.
- **Most frequent journals:** PLoS One 44, Cureus 22, Medicine (Baltimore) 11, World J Gastroenterol 9,
  Sci Rep 8, World J Clin Cases 8, Diagnostics (Basel) 8, J Clin Med 7.
- **Licences:** CC BY 254, CC BY-NC 158, CC0 3, other or unclear 8.
- **Kinds of the 115 liver ultrasound figures, by legend words:** B-mode 60 (no elastography, Doppler or contrast
  word), contrast-enhanced 24, elastography 14, Doppler 9, mixtures 8. 39 of the 115 state panel letters. By
  licence: CC BY 76, CC BY-NC 35, other or unclear 4.

## Raw files and scripts (not in git)

Kept on the common box, the machine02 share that holds the public data root
(`$SONOAI_PUBLIC_DATA_ROOT/paper_figures_epmc_t448_2026-12-09/`, 60 MB):
- `q_cap_hep.json`, `q_cap_norm.json`, `q_abs_norm.json`, `q_abs_hep.json`: the full search results of Q1, Q2,
  Q3 and Q4 (Europe PMC lite records). `q_hep.json` is an earlier two-term form that returned 0.
- `pmcids.json`: the 493 PMCIDs requested. `xml/`: the 501 article XML files retrieved.
- `figs.jsonl`: one JSON line per figure with all rule flags and the legend (the source of figures.csv).
- `hand.json`, `hand2.json`: the legends read by hand in rounds 1 and 2; `sel.json`: the hepatitis and strict
  normal-liver selections.
- `scripts/`: `epmc.py` (search with cursor paging), `fetch.py` (XML download, 6 parallel requests, 4 tries),
  `classify.py` (legend rules and licence), `summ.py` (the counts of the journal note), `build.py` (these log
  files). The scripts have the agent's scratch paths written in; change them before running again.

## How to reuse it for the next figure collection

- **Finish Q4.** 1,671 Q4 articles were never requested (status `not requested`). `fetch.py` on their PMCIDs at
  6 parallel requests takes about 2 to 5 hours (server speed 5 to 12 articles per minute, measured on this run).
  The random sample suggests 0 more hepatitis B-mode figures (exact Poisson 95% upper bound 45).
- **Other topics.** Change the four queries in `epmc.py` and the word rules in `classify.py` (organ, disease,
  image-kind words). The flags `chart_or_scheme`, `animal` and `image_kind` carry over to any organ.
- **Rule errors to expect** (journal note, section 4): flowcharts and plots called "images", magnetic resonance
  elastography counted as ultrasound, "porta hepatis" misspelt as "hepatitis", animal studies. All four are
  handled in `classify.py`; check new rules by reading about 60 legends by hand.
- **What this search did not cover.** Books (for example the NCBI Bookshelf), papers that are not open access,
  case text outside the legends, and the images themselves. Cutting figure panels, storing figure images and
  licence handling are the open points of TASK-448, still undecided.
