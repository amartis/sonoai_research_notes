# 2026-12-02

Current status: [epic 4 status page](../../epics/epic4-public-ultrasound-datasets.md). This note is a dated log and is not kept up to date.

Round 8, the last of this session, of the search for public ultrasound datasets missing from the
census of epic 4 (public ultrasound datasets,
[DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md), the epic 4 mission).
The census is the 271-row dataset list of the
[stage 1 study](../../literature/epic4-public-ultrasound-datasets-study.md). Previous logs:
[round 6](2026-12-02-epic4-census-gap-search-round6-claude.md) and
[round 7](2026-12-02-epic4-census-gap-search-round7-claude.md); round 6 links the earlier ones.
Written by Claude (Fable 5.2) at the user's request. Not a decision and not part of the census.
Public dataset names only; no project data.

**Trust level.** Content comes from the description page (README) of each code repository, or from
a row of a curated list. No dataset file was downloaded and no image was opened. Licences given
here are those of the repository, which may cover the code only.

## Done

- GitHub repository search without a login: 4 queries, 228 repositories, plus the results fetched
  in round 5. Most hits are code that uses known sets.
- Two curated lists were compared with the census by name and link: an atlas of 106 open ultrasound
  sets (updated 2026-10-08, already a source of the census) and a list of breast sets.
- The description pages of 8 repositories were read.

## Observations

| # | Dataset | Content as the page states | Labels | Access |
|---|---|---|---|---|
| 1 | [Thyroid robotic scanning set SCUTG8K](https://github.com/Ciel04sk/SCUT_Thyroid_DataSet) (paper doi:10.1038/s41467-024-48421-y) | thyroid scans of 70 volunteers by a robot, plus scans with a portable device | not stated | shared cloud drive folder; MIT licence on the repository |
| 2 | [US3M](https://www.kaggle.com/datasets/timesxy/multimodal-breast-ultrasound-dataset-us3m) (row of the atlas) | breast, 1,532 images of 248 patients in B-mode, colour Doppler and elastography | class | Kaggle; page not read |
| 3 | [Kidney images of a Beijing group](https://github.com/CGPxy/Ultrasound-Dataset) | 200 kidney images, and a breast set; more promised | not stated | page not read further |

Table 1. New candidates of round 8.

Leads: a repository of clinical and point-of-care ultrasound data of patients with Lassa fever
([link](https://github.com/cvisb/data_lassa-hemodynamics), not read); mouse and rat brain
microvessel sets on Zenodo and a mouse liver tumour contrast set on Mendeley Data, named in the atlas.

Found and set aside:

- Already in the census: the rectal cancer video set ERUS-10K, the open kidney set, the lung video
  set COVID-BLUES, the heart contrast set EchoCP, the muscle-tendon junction set.
- A 1,200-image breast set is cut from the public BUSI set.
- The atlas has 13 rows the census lacks by name; 6 of them are rows of this session's earlier logs
  (the lung tumour set, the optic nerve set, the perianal fistula set).

Method notes: a GitHub search needs a star threshold and a narrow query; a query with "OR" returned
unrelated repositories. Hugging Face was not searched again (its search matches repository names
only, round 3 log).

Totals of the session over all seven logs, counted by hand from their tables on 2026-12-02 (rows
of the round 3 to round 8 tables with open files; a few rows hold two sets): 82 table rows that the
census lacks. Of these, 27 state segmentation or detection labels (11 of them also class labels)
and 17 more state class labels only, so 44 state labels of one of the two kinds. A further 5 carry
reports or question-answer text only. The other 33 are images or raw signals only, or their record
does not say what the annotation is. About 40 leads are restricted, on request or without a host.
The counts rest on the uploaders' descriptions; no file was opened to confirm a label.

## Next

1. Add the confirmed rows of the seven logs to the census in research round 2 of the stage 1 study,
   with licences judged under [DEC-143](../../decisions/DEC-143-public-sets-no-licence-usable.md)
   (sets with no licence stated are usable; stated licences still bind).
2. Decide which join the downloads of
   [DEC-142](../../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md) (disease-label
   sets in the common box public folder). The liver haemangioma and liver cancer set and the
   biliary atresia set of the round 6 log are the closest to the project's labels. This needs the user.
3. Kaggle and IEEE DataPort stay under-covered without an account
   ([DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) point 4, the
   open point on credentials).
