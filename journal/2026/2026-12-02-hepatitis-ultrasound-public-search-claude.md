# 2026-12-02

A search for a public ultrasound dataset with a "hepatitis" label, and the reasons why earlier
searches found none. Written by Claude (Fable 5.2) at the user's request. It serves research epic 5
(liver hepatitis; mission [DEC-139](../../decisions/DEC-139-epic5-mission-liver-hepatitis.md), an
image-level hepatitis score on dataset version 261023; [epic page](../../epics/epic5-liver-hepatitis.md))
and research epic 4 (public ultrasound datasets; mission
[DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md);
[epic page](../../epics/epic4-public-ultrasound-datasets.md)). Exploratory. Not a decision and not
part of the census (the 271-row dataset list of the
[stage 1 study](../../literature/epic4-public-ultrasound-datasets-study.md) of epic 4).

**Journal of a board task.** Since 2026-12-03 this note is the journal of
[TASK-392](../../../backlog/tasks/task-392%20-%20Epic-4-public-hepatitis-ultrasound-dataset-search-and-follow-up-with-its-journal-records-of-the-nearest-liver-sets-Kaggle-liver-fibrosis-severity-upload-F0-F4-dedup-Chinese-report-set-DEC-142.md)
(epic 4: public hepatitis ultrasound dataset search and follow-up), at the user's request. Each
step of that task's plan adds an entry under its date in Section 9, and the task's step note names
the entry. Sections 1 to 8 are the state of 2026-12-02; they are not rewritten, apart from dated
pointers to Section 9.

**Trust level.** Record pages, record listings, search results, abstracts and data availability
statements were read by script on 2026-12-02. No dataset archive was downloaded and no image was
opened. One public label file (79.5 kB, Table 2 row 2) was fetched into the session's temporary
folder, and only its column names and value counts were read. Counts are as the sources state
them; none was reproduced. Project facts are aggregates from committed records, named where used.
This holds for Sections 1 to 7. Section 8 reports three later steps of the same day, done after
the user approved them: there, one set was downloaded and files were counted on disk. Section 9
(from 2026-12-03) reports further approved steps: files were counted on disk and in archive
listings, and one more project table was read by script. In no step was an image opened. No
report text was read, with one exception that the user approved (Section 9, second entry of
2026-12-03): a script counted, in the liver reports of one set, the reports that contain each of
five words, and printed only the counts; no report text was shown, quoted or stored.

Terms. **B-mode**: the ordinary grey-scale ultrasound image. **Hepatitis**: inflammation of the
liver. **Fibrosis stage F0 to F4**: the amount of scar tissue as scored on a biopsy (METAVIR
scoring system); F4 is cirrhosis. **Elastography**: an ultrasound measurement of liver stiffness,
either shear wave elastography (**SWE**) or transient elastography (**TE**, the FibroScan device,
in kPa). **NAFLD** and **NASH**: non-alcoholic fatty liver disease and non-alcoholic
steatohepatitis (fat plus inflammation). **Data statement**: the "data availability" paragraph of a
paper. **Kappa**: agreement between two readings beyond chance (0 = chance, 1 = perfect).

## Done

- Searched for the word "hepatitis" together with ultrasound words in the record interfaces of 7
  data hosts, in one index of dataset DOIs, in code repositories, in two curated lists of public
  ultrasound sets and one benchmark, and with about 25 web searches in English, Chinese, Korean
  and Japanese (Table 3).
- Read the data statements of 174 open-access papers on machine learning for liver ultrasound
  (Table 1, reason 3).
- Checked each candidate at its own record page (Table 2).

## Summary

1. **No public ultrasound image set with a hepatitis label was found.** Not as a class, a mask, a
   box or a report tag, on any host searched (Table 3). Sure for the large hosts (Zenodo, Kaggle,
   Hugging Face, figshare, Mendeley Data, Dryad, Harvard Dataverse, PhysioNet, IEEE DataPort,
   Science Data Bank through the DOI index). Less sure for Roboflow Universe and the Chinese
   platforms, which were reached only through web search (Section 5).
2. **Why: B-mode ultrasound cannot establish hepatitis, so nobody labels images with it.**
   Hepatitis is set by blood tests and biopsy. Research groups label what has a reference
   standard: fibrosis stage, fat grade, sometimes the inflammation grade of the biopsy. In their
   papers "hepatitis" names the patients, not the label (Table 1, reasons 1 and 2).
3. **The cohorts that would fit are not released.** Of 174 open-access papers, 11 name a public
   source and none of these is a hepatitis image set; 56 say "on request", 17 say not available,
   65 have no statement (Table 1, reason 3).
4. **The closest public material is labelled with fibrosis stage, not hepatitis** (Table 2): the
   Kaggle F0 to F4 set the project already holds (6,323 images), a second Kaggle set that is new
   to the census (1,772 labelled images, FibroScan and SWE labels, source unknown), two fatty
   liver sets, and two sets of images with Chinese reports whose content was not checked.
5. **Earlier searches did not miss it.** The census and its eight gap-search rounds (latest:
   [round 8](2026-12-02-epic4-census-gap-search-round8-claude.md)) searched by organ and task.
   This round searched for the word itself and read data statements; the result is the same.
6. **Follow-up on the same day (Section 8).** The Kaggle F0 to F4 set has its stage labels, but
   only 1,536 of its 6,323 files are distinct images. The new Kaggle set is on disk. The
   project's table of Roboflow Universe projects holds no hepatitis project (0 of 216). The
   report set of point 4 is not downloaded yet.
7. **Journal entry of 2026-12-03 (Section 9).** The hepatitis queries of the project's Universe
   scraper have run: they found 46 candidate projects, 2 of them name hepatitis, and neither
   looks like ultrasound. So Roboflow Universe has no hepatitis ultrasound set either, as far as
   these queries reach; point 1 is now surer for Universe. The new Kaggle set is unpacked and
   checked against its archive. The report set of the PLA General Hospital is on disk and
   intact: its liver part has 3,577 images of 1,784 report numbers; its reports were not read.
   The work is now a board task of epic 4, TASK-392 (public hepatitis ultrasound dataset search
   and follow-up), and this note is its journal.
8. **Second journal entry of 2026-12-03 (Section 9).** The liver reports of the report set of
   the PLA General Hospital do not name hepatitis: 0 of 1,394 reports contain the Chinese word
   for it, 0 the words for cirrhosis and for fatty liver, 1 the word for diffuse and 2 the words
   for a coarsened echo (counted by script, counts only, with the user's approval). The public
   file holds the findings of each report and, most likely, not its diagnosis (inference from
   these counts). So this set gives no hepatitis label either, and point 1 holds for it too. Its
   liver part is unpacked: 3,577 images, of which 2,784 have a report.
9. **Third journal entry of 2026-12-03 (Section 9).** A search of public pages for the source
   of the new Kaggle set found the names of its 7 box classes and a probable hospital of origin
   of its liver lesion part (a hospital in Bangkok; my inference, not confirmed), but no page of
   the organiser and no source of its fibrosis part. The second report set of point 4 (Union
   Hospital) is not an open image set: its page asks for a subscription and lists one small
   document, no image archive.

## 1. Why no such set exists

Table 1. Reasons why a public hepatitis-labelled ultrasound set does not exist, with the evidence
read on 2026-12-02. n is given with each count.

| # | Reason | Evidence |
|---|---|---|
| 1 | **Hepatitis has no specific B-mode sign.** It is a diagnosis of blood tests and biopsy. | In 47 children with acute viral hepatitis the most frequent ultrasound finding was a thick gallbladder wall (39 of 47, 82.9%), not a liver sign; the bright-wall liver pattern was seen in 30 of 47 (63.8%) [1]. In 1,738 patients with chronic hepatitis C, ultrasound signs found 254 of 748 cases of compensated cirrhosis (sensitivity 34.0%, specificity 97.1%) [2]; my inference: hepatitis before cirrhosis is seen even less. More sources: Section 3.4 (hepatitis on ultrasound) of the [epic 5 literature study](../../literature/epic5-liver-disease-continuum-label-ambiguity-study.md) (liver disease as a continuum). |
| 2 | **Research labels are the things with a reference standard; "hepatitis" names the cohort.** | Europe PMC lists 76 papers with hepatitis, an ultrasound word and a machine-learning word in title or abstract. Their labels are biopsy results. Examples: 598 chronic hepatitis B patients with 2,139 images from 6 hospitals, label = fibrosis stage [3]; 532 + 180 chronic hepatitis B patients, labels = fibrosis stage and inflammation grade, on elastography images [4]. A search for a class named "hepatitis" cannot find them. |
| 3 | **These cohorts are not released.** | Data statements of 174 open-access papers (of 295 image-based papers found; pattern-matched, not read by hand): none found 65, "on request" 56, not available 17, in the paper or its supplement 8, other (mostly reviews) 17, names a public source 11. Of the 11: 3 point to the same Kaggle fibrosis set (Table 2 row 1), 1 to a liver mass set, 1 to an image-quality set, the rest to code or other imaging. Subset with hepatitis in title or abstract (n = 21): on request 9, none found 5, not available 3, in the paper 2, other 1, public source 1 (a code repository of 11 kB). Reasons named in the 73 statements that withhold data (one statement can name several): none 50, ethics or consent 14, privacy 11, law or hospital policy 6. Example: "not publicly available due to restrictions by privacy laws" [5]. |
| 4 | **Public ultrasound releases aim at other targets.** | A 2025 survey of 72 public ultrasound sets lists eight with liver images: fat, focal masses, image enhancement, reports; none for hepatitis [6]. A curated atlas has 10 liver and gallbladder entries, none for hepatitis [7]. A 2026 benchmark of ultrasound models takes its liver tasks from two sets, a liver mass set and a fatty liver set [8]. |
| 5 | **Without a reference the word is unstable, also in our own data.** | The two labeling passes of dataset version 261023 agree on hepatitis with kappa = 0.055 on 2,244 liver regions; of 376 regions one pass called hepatitis, the other outlined some diffuse liver disease in 368 (97.9%) but hepatitis in 37 (9.8%) ([hepatitis pass-disagreement note](2026-12-01-hepatitis-pass-disagreement-claude.md)). A public set labelled by readers alone would carry the same problem. |

## 2. Closest public material

Table 2. Public material nearest to a hepatitis ultrasound set, as found on 2026-12-02. "Relation"
says how far the label is from hepatitis. No row holds a hepatitis label.

| # | Set | Content as the source states | Label and its reference | Relation to hepatitis | Access | In the project |
|---|---|---|---|---|---|---|
| 1 | Liver fibrosis F0 to F4, Kaggle re-upload of Joo et al. 2023 [9] | 6,323 B-mode images: F0 2,114, F1 861, F2 793, F3 857, F4 1,698 (Kaggle description) | Fibrosis stage from biopsy or surgery. The same two hospitals later reported 7,920 images of 933 patients, all with biopsy or liver resection [10] | Patients who had a biopsy or surgery; the papers name ultrasound as the follow-up test for "chronic hepatitis or liver cirrhosis" but do not report the cause of disease of the patients; the stage measures scar, not inflammation | Open; CC BY-SA 4.0 set by the uploader, who is not an author; the authors' own statement is "on reasonable request" [10] | On disk since 2026-12-01 ([record](../../../docs/datasets/public/liver-fibrosis-f0-f4-kaggle.md)); see Section 4, point 1 |
| 2 | "Liver Fibrosis Severity Prediction", Kaggle, two parts (label files; images named "Medical Image Prediction 1_1") [11] | Train: 1,438 images of 422 subjects; test: 334 images. Three views in train: intercostal 490, liver with right kidney 478, subcostal hepatic vein 470. Images: 4.6 GB of PNG | SWE stage (F0-1 1,212; F2 146; F3 17; F4 30; missing 33) and FibroScan stiffness (2.4 to 46.0 kPa) with its stage (F0 1,022; F1 191; F2 84; F3 54; F4 87), train part | Fibrosis by elastography; cause of disease unknown | Open; Apache 2.0 set by the uploader; no description, no paper, source unknown; the label part has 9 downloads | New: not in the census. B-mode is inferred from the view names |
| 3 | Saudi NAFLD set [12] | 10,352 images of 384 patients | Fat grade and fibrosis stage from biopsy | Fatty liver patients; the paper diagnosed NASH from the biopsy score, but the atlas entry says raw scores are not released [7] (files not opened) | Signed agreement, non-commercial research only | Held back in [TASK-347](../../../backlog/tasks/task-347%20-%20Later-epic-4-downloads-public-ultrasound-sets-skipped-or-behind-an-agreement-in-TASK-338-and-TASK-339-DEC-142.md) (later epic 4 downloads: sets behind an agreement) |
| 4 | BEHSOF | 1,669 images of 113 people (census) | Fatty liver with FibroScan-based fat and fibrosis grades, as a 2026 study used it (95 patients with 1,328 images and 18 patients with 185 images) [13] | Fatty liver patients | Open (third-party copy) | On disk ([record](../../../docs/datasets/public/behsof-kaggle.md)) |
| 5 | Two sets of images with Chinese reports: (a) PLA General Hospital [14]; (b) Union Hospital, Wuhan [15] | (a) liver part: 1,395 patients in the paper, 1,394 records in the public archive, two images and one free-text finding each [7]. (b) 9,695 images in 4,109 examinations of thyroid, breast and liver; liver share not stated | Free-text findings written by the examining doctor | The same kind of label as epic 5's (a reader's words). Whether the liver reports name hepatitis or diffuse change was not checked: it needs the download. Checked on 2026-12-03 for (a): no liver report names hepatitis (Section 9, second entry of 2026-12-03). For (b): its page asks for a subscription and lists no image archive (Section 9, third entry of 2026-12-03) | (a) Google Drive, no licence stated, usable under [DEC-143](../../decisions/DEC-143-public-sets-no-licence-usable.md) (public sets with no licence stated are usable). (b) IEEE DataPort, CC BY 4.0; download terms not checked | In the census (stage 1 notes; [round 6](2026-12-02-epic4-census-gap-search-round6-claude.md)); not downloaded |
| 6 | Figures of open-access papers | 556 open-access articles (710 with closed ones) have figure legends with "hepatitis" and an ultrasound word (Europe PMC; counted per article, the two words may sit in different legends). Open-i lists 1,175 ultrasound-type figures matching "hepatitis" | The legend text | Upper bounds; how many show a liver with hepatitis was not checked | Per article licence | Not collected; opening journal figures and saving them in the shared literature folder each need the user's approval per task |
| 7 | OpenMultiModalLiverCirrhosisDataset, Zenodo [16] | 1,080 cases with MRI, CT and ultrasound volumes, F0 to F4 | None: "fully synthetic" by its author's own page | Not usable as real data | Open, CC BY 4.0 | New; listed so it is not mistaken for patient data |
| 8 | Hospital cohorts of chronic hepatitis B (Table 1, reason 2) | Hundreds of patients each | Biopsy fibrosis stage; inflammation grade in [4] | The only data with an inflammation label | "On request" from the authors | Not asked |

## 3. Search log

Table 3. Sources searched on 2026-12-02 and what they returned. "Hits" counts records returned;
"Hepatitis image sets" counts ultrasound image sets with a hepatitis label among them.

| Source | How | Hits | Hepatitis image sets |
|---|---|---|---|
| Zenodo | Record interface, 3 queries (hepatitis; liver; fibrosis or cirrhosis; each with ultrasound words), type dataset, all pages | 98 unique records | 0 |
| Kaggle | Dataset listing without a login, 17 queries, all pages for "hepatitis" | 328 unique datasets (232 for "hepatitis") | 0 |
| Hugging Face | Name search, 15 words; full-text search of dataset cards for "hepatitis ultrasound" | 418 unique datasets; 121 cards | 0 |
| DataCite (index of dataset DOIs: Zenodo, figshare, Mendeley Data, Dryad, IEEE DataPort, Science Data Bank, Dataverse and others) | 3 queries on title and description, 1 by repository name, 1 with Chinese words | 338 unique DOIs; 103; none relevant | 0 |
| PhysioNet | Full list of published projects | 779 project versions, 27 with an ultrasound word | 0 |
| OSF, Harvard Dataverse, Dryad | Search interfaces | 1, 3 and 4 | 0 |
| GitHub | Repository search, 4 queries | 2 for "hepatitis ultrasound"; 10 and 23 for liver and fibrosis ultrasound | 0 (code that uses known sets) |
| Europe PMC | 4 queries on title and abstract; data statements of 174 open-access full texts | 483 papers, 295 image-based | 0 |
| Curated lists | Survey of 72 public sets [6]; atlas, liver and gallbladder section [7]; benchmark [8] | 8, 10 and 2 liver entries | 0 |
| Web search | About 25 queries in English, Chinese, Korean and Japanese, some limited to Roboflow Universe, to Chinese data platforms and to the Korean AI-Hub | - | 0 |

## 4. Other findings for epic 4

1. **The Kaggle F0 to F4 record may be wrong about its labels.** The Kaggle file listing shows
   class folders: the first 20 entries all sit under a folder named F0, and the description gives
   the five class counts above (sum 6,323). The project's
   [record](../../../docs/datasets/public/liver-fibrosis-f0-f4-kaggle.md) of this set says the
   archive has no class folders and no label file. Not checked on disk at this point. A listing
   of the kept archive would settle it. Checked later the same day: the record was wrong
   (Section 8, point 1).
2. **The paper of that set is verified.** Joo et al., *IEEE Access* 11:9920-9930 (2023), is in
   Crossref [9]; the record marks it "unverified".
3. **LUS-7Seg has a source record.** Mendeley Data, 2026: 10,507 images of 2,415 healthy
   subjects, masks of liver and gallbladder, CC BY 4.0 [17]. The census had it as a Kaggle upload
   of unknown origin.
4. **One more fatty liver set.** Brown University, 2016: 488 images of 288 patients with random
   liver biopsies, labelled with the fat percentage from pathology [18]. Not in the census. Its
   licence was not read.
5. **The i-squared liver detection set** (Kaggle, 3.3 GB, in the census without a description)
   has 7 box classes, among them focal fatty change, focal fat sparing, liver cancer and cyst,
   according to a participant's code page [19]. Focal findings, not hepatitis.

## 5. Not done, and limits

- **Roboflow Universe** refused scripted page reads (HTTP 403). It was searched only through web
  search limited to its site. The project's own index of Universe (epic 2, Roboflow Universe
  scraping) was not read: its tables need the user's ok. Its project table was read later the
  same day (Section 8, point 2).
- **Not searched:** Kaggle competitions (login needed), Synapse, Academic Torrents (the page gave
  no result list to a script), the NIDDK Central Repository (data of liver studies funded by the
  US National Institutes of Health; the page gave no text to a script).
- **Thin coverage:** Chinese platforms (Baidu AI Studio, Tianchi, ModelScope, OpenDataLab), the
  Korean AI-Hub and Japanese sources were reached through one web search each.
- **The data statements** were sorted by word patterns. "None found" (65) includes statements in
  a form the pattern missed. The 483 papers include reviews and some papers on other imaging.
- **Row 2 of Table 2**: the image count was not read (the listing stopped on a network error);
  B-mode is inferred from the view names, because no image is opened. The image count was read
  later the same day (Section 8, point 3).

## 6. Proposals (nothing decided)

1. **Stop looking for a set named hepatitis; use fibrosis-stage sets as the public stand-in.**
   Rows 1, 2 and 4 of Table 2 are open. A first use: check that the epic 5 hepatitis score rises
   with the fibrosis stage on images it never saw. Before that, settle point 1 of Section 4.
2. **Download row 2 of Table 2** (4.6 GB; a download task for epic 4 with the storage rules of
   [DEC-142](../../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md), the epic 4
   list of disease-label sets) and find its source.
3. **Download row 5(a) of Table 2 and count the liver reports** that name hepatitis or a diffuse
   change of the liver texture. The word list needs a reader of Chinese medical reports. Done on
   2026-12-03 with a starting list of five words; the result is negative (Section 9, second
   entry of 2026-12-03).
4. **Search Roboflow Universe through the epic 2 index**, after the user's ok for its tables, and
   add the word to the next discovery run if it was not a keyword.
5. **Write to the authors of the hepatitis B cohorts** (row 8 of Table 2) only if an inflammation
   label is worth weeks of waiting; such requests often come with a non-commercial condition.

## 7. Sources

Each entry: its number within the group, then in bold the number cited in the text. Read on
2026-12-02 unless an entry gives another date. A = abstract or record page read; F = full text
searched by keyword.

1. **[1]** Children with acute viral hepatitis, ultrasound findings. *BMC Res Notes* 2021. [doi:10.1186/s13104-021-05510-1](https://doi.org/10.1186/s13104-021-05510-1). F.
2. **[2]** Ultrasound for compensated cirrhosis in chronic hepatitis C. *Medicine (Baltimore)* 2019. [doi:10.1097/MD.0000000000016270](https://doi.org/10.1097/MD.0000000000016270). F.
3. **[3]** Paired liver-spleen high-frequency ultrasound network, chronic hepatitis B. *J Gastroenterol* 2026. [doi:10.1007/s00535-025-02331-y](https://doi.org/10.1007/s00535-025-02331-y). A.
4. **[4]** Dual-task network for fibrosis and inflammation, chronic hepatitis B. *J Clin Transl Hepatol* 2022. [doi:10.14218/JCTH.2021.00447](https://doi.org/10.14218/JCTH.2021.00447). F (data statement: on request).
5. **[5]** Deep learning radiomics of elastography, international study. *Vis Comput Ind Biomed Art* 2025. [PMC12354435](https://pmc.ncbi.nlm.nih.gov/articles/PMC12354435/). F (data statement).
6. **[6]** Survey of public ultrasound datasets and models. *NPJ Digit Med* 2025. [doi:10.1038/s41746-025-02162-4](https://doi.org/10.1038/s41746-025-02162-4). F.
7. **[7]** Atlas of open medical ultrasound datasets, liver and gallbladder section and entries 0506, 0508, 1903. [github.com/eliasstenhede/open-medical-ultrasound-datasets](https://github.com/eliasstenhede/open-medical-ultrasound-datasets). F.
8. **[8]** UltraBench 2. [arXiv:2609.28610](https://arxiv.org/abs/2609.28610). F.
9. **[9]** Joo et al. Classification of liver fibrosis from heterogeneous ultrasound image. *IEEE Access* 2023;11:9920-9930. [doi:10.1109/ACCESS.2023.3240216](https://doi.org/10.1109/ACCESS.2023.3240216) (Crossref record). Kaggle copy: [vibhingupta028/liver-histopathology-fibrosis-ultrasound-images](https://www.kaggle.com/datasets/vibhingupta028/liver-histopathology-fibrosis-ultrasound-images), version of 2024-08-27. A.
10. **[10]** Automated classification of liver fibrosis stages using ultrasound imaging. *BMC Med Imaging* 2024. [doi:10.1186/s12880-024-01209-4](https://doi.org/10.1186/s12880-024-01209-4). F.
11. **[11]** Kaggle: [thapakornsae/liver-fibrosis-severity-prediction](https://www.kaggle.com/datasets/thapakornsae/liver-fibrosis-severity-prediction) (label files) and [thapakornsae/medical-image-prediction-1-1](https://www.kaggle.com/datasets/thapakornsae/medical-image-prediction-1-1) (images), both updated 2025-10-12. Record pages and the train label file.
12. **[12]** Saudi NAFLD ultrasound dataset. *Data Brief* 2025. [doi:10.1016/j.dib.2024.111266](https://doi.org/10.1016/j.dib.2024.111266); data [doi:10.17605/OSF.IO/C2YG8](https://doi.org/10.17605/OSF.IO/C2YG8). F.
13. **[13]** Deep learning for steatosis and fibrosis with a FibroScan-labelled ultrasound dataset. *Abdom Radiol* 2026. [doi:10.1007/s00261-025-05309-9](https://doi.org/10.1007/s00261-025-05309-9). A.
14. **[14]** Li et al. Ultrasound report generation with cross-modality feature alignment. *IEEE Trans Med Imaging*. [doi:10.1109/TMI.2024.3424978](https://doi.org/10.1109/TMI.2024.3424978); [arXiv:2406.00644](https://arxiv.org/abs/2406.00644); data link on [github.com/LijunRio/Ultrasound-Report-Generation](https://github.com/LijunRio/Ultrasound-Report-Generation). F (arXiv).
15. **[15]** Ultrasonic report data, IEEE DataPort, 2026. [doi:10.21227/g85n-vd10](https://doi.org/10.21227/g85n-vd10). A.
16. **[16]** OpenMultiModalLiverCirrhosisDataset. [doi:10.5281/zenodo.18950333](https://doi.org/10.5281/zenodo.18950333); author's page [github.com/drsanjayagal/OpenMultiModalLiverCirrhosisDataset](https://github.com/drsanjayagal/OpenMultiModalLiverCirrhosisDataset). A.
17. **[17]** LUS-7Seg. Mendeley Data, 2026. [doi:10.17632/cwc37g672d.1](https://doi.org/10.17632/cwc37g672d.1). A.
18. **[18]** Wu et al. Quantitative analysis of ultrasound images for computer-aided diagnosis. *J Med Imaging* 2016;3(1):014501. [doi:10.1117/1.JMI.3.1.014501](https://doi.org/10.1117/1.JMI.3.1.014501); data: Brown Digital Repository, [item bdr:841731](https://repository.library.brown.edu/studio/item/bdr:841731/). A.
19. **[19]** Code page of a participant of the i-squared hackathon. [github.com/Squidisverycool/ISquaredHackathonMedviz](https://github.com/Squidisverycool/ISquaredHackathonMedviz). F.
20. **[20]** Chaiteerakij et al. Artificial intelligence for ultrasonographic detection and diagnosis of hepatocellular carcinoma and cholangiocarcinoma. *Sci Rep* 2024;14. [doi:10.1038/s41598-024-71657-z](https://doi.org/10.1038/s41598-024-71657-z). F (open-access text, read on 2026-12-03).

## 8. Follow-up on 2026-12-02, after the user's approvals

The user read the result above and approved three steps on the same day: (1) list the folders of
the kept copy of the Kaggle F0 to F4 set (Table 2 row 1); (2) read the epic 2 project table of
Roboflow Universe (the table of Universe projects kept by epic 2, Roboflow Universe scraping) and
search it for "hepat"; (3) download the new Kaggle set (Table 2 row 2) and the report set of the
PLA General Hospital (Table 2 row 5a). No image was opened in any step. The command reviewer (the
project's check of shell commands against the command policy) was asked before the downloads.

Table 4. The three approved steps of 2026-12-02 and their results. Counts are from files on disk
or from the table named; n is given with each count.

| Step | What was done | Result |
|---|---|---|
| 1. Kept copy of the Kaggle F0 to F4 set | Files counted per folder; SHA-256 of every file; first bytes of every file; the zip's own directory | The stage labels exist: five class folders with 2,114, 861, 793, 857 and 1,698 files (n = 6,323), equal to the Kaggle description. Only 1,536 files are distinct: 4,787 (75.7%) are exact copies of another file of the same class |
| 2. Epic 2 project table of Roboflow Universe | Newest version (2026-12-02): project names, class names and search queries of its 216 projects (261,430 images) | 0 of 216 projects have a hepatitis word in name or classes. The table holds only projects found by 12 general ultrasound queries; the hepatitis queries of the discovery settings found none of them |
| 3a. New Kaggle set (Table 2 row 2) | Both archives downloaded to the common box public folder (the folder on machine02 shared by all machines); zip test; counts from the zip directory; not unpacked | On disk and tested (image archive 4,326,568,799 bytes, no zip errors). It holds two parts: a fibrosis part of 2,219 PNG images, 1,772 with a label row, and a liver lesion part of 14,448 JPG images, 7,222 with box labels |
| 3b. Report set of the PLA General Hospital (Table 2 row 5a) | Not downloaded; only the notice page of the link was read | The Google Drive link answers with the notice "can't scan this file for viruses" for one 366 MB RAR file. Passing that notice by script was blocked for an earlier agent, and the command reviewer denied a second try until the user answers a question about this step. The user downloaded the file on 2026-12-03 (Section 9, point 4) |

1. **The Kaggle F0 to F4 set has its labels, and three of four files are copies.** The stage of
   an image is the name of its folder; the five counts equal the uploader's description (Table 2
   row 1). By SHA-256 of the file bytes, the 6,323 files hold 1,536 distinct contents: 317, 296,
   308, 308 and 307 for F0 to F4. 1,438 contents appear in 2 to 18 files each; 98 appear once.
   No content appears in two classes. The zip's own directory gives the same count (1,536
   distinct pairs of CRC-32 and size). So the set is about 300 distinct images per stage, copied
   up to the class sizes of the description. Of the 5,397 files with a JPG ending, 1,938 are PNG
   files by their first bytes. Consequences: a split by file puts copies of one image in both
   the training and the test part, so a result on such a split is too good; this may hold for
   the 3 papers of Table 1 (reason 3) that used this Kaggle set (not checked). Copies with
   different bytes (resized or re-encoded) were not looked for. The first version of the
   project's [record](../../../docs/datasets/public/liver-fibrosis-f0-f4-kaggle.md) said the
   archive had no class folders; the corrected record is on the branch named in point 5.
2. **Roboflow Universe is not yet searched for hepatitis by the project's scraper.** The newest
   project table lists 216 projects. None has "hepat", "HBV", "HCV", the Chinese word for
   hepatitis, "fibros", "cirrho", "steato", "fatty", "inflam" or "diffuse" in its name or class
   names; 36 have a liver word (29,234 images). All 216 were found by 12 general queries (for
   example "liver ultrasound": 56 projects). The discovery settings already hold disease queries
   ([DEC-135](../../decisions/DEC-135-epic2-query-list-staged-ultrasound-check-validation.md),
   the epic 2 query list): 577 query strings for 79 diseases, 5 of them for hepatitis in 8 languages.
   No project of the table was found by any disease query. Most likely these queries were not
   run yet (my inference): DEC-135 dates from 2026-11-30, and the board's milestone text already
   gives 216 candidates for 2026-10-23. The list of all discovery candidates would tell; it is
   another file and needs its own ok from the user. Proposal 4 of Section 6 is therefore moot
   in one part: the word is already a query. Checked on 2026-12-03 in that list: the disease
   queries have run since, so the inference above no longer holds (Section 9, point 2).
3. **The new Kaggle set is on disk, and its archive holds two sets.** Counts are from the zip
   directory and the label files; nothing was unpacked (unpacking needs the user's ok).
   Fibrosis part: 2,219 PNG images; 1,438 have a row in the train label file (422 subjects),
   334 a row in the test label file, 447 no label row. Train labels: FibroScan stiffness 2.4 to
   46.0 kPa (median 4.8) with its stage (F0 1,022; F1 191; F2 84; F3 54; F4 87) and the SWE
   stage (F0-1 1,212; F2 146; F3 17; F4 30; none 33). The test file gives both stages but no
   stiffness. The two stages agree in 1,173 of the 1,405 train rows that have both (83.5%), when
   FibroScan F0 and F1 count as SWE F0-1; among the 210 rows with a FibroScan stage of F2 or
   higher they agree in 55 (26.2%). So the label is a measurement that a second measurement
   often contradicts at the higher stages. Second part, not known before the download: 14,448
   JPG images of liver lesions, 7,222 of them with a box label file (8,709 boxes, 7 classes).
   Source: still unknown. The files are laid out as for a prediction contest (train file, test
   file, empty answer form), and the 7 box classes match the liver detection data of the
   iSquared Hackathon that the census lists as another Kaggle upload (Section 4, point 5); so
   both parts are probably data of that hackathon (my inference; organiser and hospital not
   found). Row 2 of Table 2 said "1,772 labelled images"; that count is confirmed. Unpacked on
   2026-12-03 (Section 9, point 3). Source search of 2026-12-03: Section 9, third entry.
4. **A RAR file can be unpacked on machine01.** The report set is one RAR file. 7-Zip 26.00 is
   installed on machine01 and lists RAR among its formats; an earlier task note said that no
   RAR tool exists. Not tried on a file. Tried on 2026-12-03: 7-Zip lists the archive but
   cannot decompress it; a system library can (Section 9, point 4).
5. **Records and board.** The corrected record of the F0 to F4 set, a new record of the new
   Kaggle set (`docs/datasets/public/kaggle-liver-fibrosis-severity.md`) and its entry in the
   list of public sources of the data catalog (epic 8) are on the branch
   `claude/dev02/public-liver-sets-records` of the code repo, not merged on 2026-12-02. The
   open steps are one board task in Triage, TASK-392 (then named "epic 4 follow-up of the
   hepatitis dataset search"): unpack and check the new set, remove the copies of the F0 to F4
   set, get the report set, search Universe after its hepatitis queries have run. Since
   2026-12-03 the records are merged, and TASK-392 is the working task of this work (Section 9,
   points 1 and 5).
6. **What this changes in Sections 2 and 6.** Table 2 row 1: the set has 1,536 distinct images
   with a stage, not 6,323. Proposal 1 (fibrosis-stage sets as the public stand-in) stands, with
   the copies removed first. Proposal 2 is done except for the source. Proposal 3 waits for the
   user's answer on the report set. Proposal 4: the table was read; the hepatitis queries exist
   but have not produced rows yet. State of 2026-12-03: Section 9, point 6.

## 9. Journal of TASK-392, from 2026-12-03

On 2026-12-03 the user asked for a board task for this work, as part of epic 4 (public ultrasound
datasets), and for the task to keep its journal. The task is
[TASK-392](../../../backlog/tasks/task-392%20-%20Epic-4-public-hepatitis-ultrasound-dataset-search-and-follow-up-with-its-journal-records-of-the-nearest-liver-sets-Kaggle-liver-fibrosis-severity-upload-F0-F4-dedup-Chinese-report-set-DEC-142.md)
(epic 4: public hepatitis ultrasound dataset search and follow-up). It existed since 2026-12-02 as
a Triage list of the open steps (Section 8, point 5); it is now the working task, with a plan of
12 steps: steps 1 to 4 are the work of 2026-12-02 (Sections 1 to 8), steps 5 to 8 the work of
2026-12-03 below, steps 9 to 12 are open. Each entry below is headed by its date.

### 2026-12-03

The user answered the three open questions of 2026-12-02: the user downloads the report set of
the PLA General Hospital (Table 2 row 5a); the epic 2 list of all discovery candidates of Roboflow
Universe may be read; and yes to unpacking the new Kaggle set (Table 2 row 2), to merging the
records and to committing this note. No image was opened and no report text was read in any step.

Table 5. The steps of 2026-12-03 (plan steps 5 to 8 of TASK-392, the board task of this work) and
their results. n is given with each count.

| Plan step | What was done | Result | How checked |
|---|---|---|---|
| 5. Unpack the new Kaggle set | The image archive was unpacked into a new folder beside it | 23,892 files, 4,609,310,834 bytes; 45.5 GiB stay free in the common box public folder | Size and CRC-32 of every unpacked file against the zip's directory; first bytes of every image file |
| 6. Epic 2 discovery list of Roboflow Universe | Read by script, as last written on 2026-12-03: for each candidate project its name, class names, tags and description (matched by word patterns, not read) and the queries that found it | 808 candidates. The hepatitis queries found 46; 2 of the 46 name hepatitis, and neither looks like ultrasound | Counts by script |
| 7. Report set of the PLA General Hospital | Archive downloaded by the user; checksum; listing; test in memory | One archive of 383,914,341 bytes, intact. Liver part: 3,577 images of 1,784 report numbers. Not unpacked | Every file decompressed in memory; size and CRC-32 against the archive's own listing |
| 8. Records and journal | One more commit on the records branch; branch merged into master; this note committed | 19 records of epic 4 sets in the list of public sources of the data catalog (epic 8), 3 of them changed or new in this work | The project's check script before the push |

1. **The task keeps this journal.** A step of the plan of TASK-392 (the board task of this work)
   ends with an entry here and a step note on the task that names the entry. The step notes hold
   the short result; this note holds the counts and how they were checked.
2. **Roboflow Universe has no hepatitis ultrasound project that the scraper's queries find.**
   The discovery list is the list of all candidate projects that the searches of epic 2
   (Roboflow Universe scraping) found, before its ultrasound check. On 2026-12-03 it held 808
   candidates (1,195,923 images by the projects' own counts), all found by keyword queries: 119
   query strings had found at least one candidate, 20 general ones and 99 disease query strings
   of [DEC-135](../../decisions/DEC-135-epic2-query-list-staged-ultrasound-check-validation.md)
   (the epic 2 query list). 291 candidates were found by at least one disease query string, for
   17 of the 79 diseases of the discovery settings. So the disease queries have run since the
   216-project table was made; the inference of Section 8, point 2 is corrected. Whether all of
   them have run is not known: the list was last written on the day of this check, and the
   search log is another file that was not read.
   **Hepatitis queries:** 4 of the 5 hepatitis query strings found candidates (34, 22, 21 and
   17; the Chinese word found none), 46 candidates together (58,220 images). Only 2 of the 46
   carry a hepatitis word in name, class names, tags or description. Both are object-detection
   projects of one workspace with one class each, and that class is the name of a skin sign (645
   and 582 images). So they are probably photographs of the skin, not ultrasound (my inference
   from the class names). The other 44 carry no liver word; their most frequent class names are
   everyday objects and digits, so the Universe search returns loosely related projects for a
   disease word. No candidate of the hepatitis queries carries an ultrasound word in its text,
   and none is in the 216-project table.
   **Diffuse liver disease in the whole list:** 163 candidates carry a liver word (169,804
   images). 26 of them also carry a word for a diffuse disease (fibrosis, cirrhosis, fat,
   inflammation or hepatitis) in name or class names. Of these 26: 21 use the same four class
   names, or a part of them, which are findings of liver tissue under the microscope (fat,
   inflammation, fibrosis and the ballooning of liver cells; 100 to 3,995 images each), so they
   are probably copies and versions of one microscopy set (my inference); 3 are the skin-sign
   projects of the workspace above; 1 is a classification project with the classes F0 to F4 and
   1,536 images, which equals the number of distinct contents of the Kaggle F0 to F4 set
   (Section 8, point 1), so it is probably a copy of that set without the duplicates (my
   inference from the count); 1 has four classes, normal and three fatty liver grades (55 images). None of the 26 carries
   an ultrasound word in its text, and none is in the 216-project table. What the ultrasound
   check of epic 2 will say about them is not known yet.
3. **The new Kaggle set is unpacked and equals its archive.** 23,892 files and 4,609,310,834
   bytes in a new folder beside the two archives; 45.5 GiB stay free
   ([DEC-142](../../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md) point 3,
   space, keeps 10 GB). Every unpacked file has the size and the CRC-32 that the zip's directory
   states, and the folder holds no other file. By their first bytes the 2,219 files with a PNG
   ending are PNG files and the 14,448 files with a JPG ending are JPEG files; unlike the F0 to
   F4 set, no ending is wrong. The record names the unpacked folder, so the next run of the
   catalog's ingest of public sets (epic 8, data catalog) will register its 16,667 image files.
4. **The report set is on disk and intact; it is not unpacked.** The user ran the download,
   because the link passes Google's notice "can't scan this file for viruses" (Section 8, Table
   4, row 3b). One RAR archive of 383,914,341 bytes; its SHA-256 is in the record. The listing
   has 17,153 files: three folders, one per organ, with 3,577 liver, 8,086 breast and 5,486
   thyroid images; three report files, one per organ (822,765 bytes for the liver); and one
   small text file. The name of an image file is two numbers joined by an underscore. By the
   first number the liver folder holds 1,784 report numbers: 1,767 with 2 images, 4 with 1 and
   13 with 3 (breast: 4,035 report numbers; thyroid: 2,738). The paper states 1,395 liver
   patients and two images chosen per report [14]; the atlas states 1,394 liver records [7]. The
   difference to 1,784 is not resolved: the report files were counted, not read (DEC-142 point
   5, report text: agents count report files but do not read, quote or summarise report text).
   **Integrity and unpacking:** the 7-Zip package of machine01 (26.00) lists the archive but
   cannot decompress it ("Unsupported Method"), so point 4 of Section 8 was too hopeful. The
   system library libarchive (3.8.5) can. With it, every one of the 17,153 files was
   decompressed in memory, and each has the size and the CRC-32 that the archive's listing
   states. The same route can unpack the liver part with no new software; it would also open
   the two ThyUS2Path archives of
   [TASK-347](../../../backlog/tasks/task-347%20-%20Later-epic-4-downloads-public-ultrasound-sets-skipped-or-behind-an-agreement-in-TASK-338-and-TASK-339-DEC-142.md)
   (later epic 4 downloads), whose record says that machine01 has no RAR tool. The paper of the
   set is verified in Crossref: *IEEE Trans Med Imaging* 44(1):19-30 (2025) [14]. Its GitHub
   repository states no licence. One temporary file of the download tool (164 bytes) is left in
   the set's folder; its removal waits for the user's ok.
   **Not known:** whether the liver reports name hepatitis or a diffuse change. That needs the
   unpacked report file and the user's decision whether a script may count reports by word.
   Both came later the same day: the count is in the second entry of 2026-12-03 below, and the
   temporary file is deleted.
5. **Records and board.** On master since 2026-12-03: the corrected
   [record of the F0 to F4 set](../../../docs/datasets/public/liver-fibrosis-f0-f4-kaggle.md),
   the [record of the new Kaggle set](../../../docs/datasets/public/kaggle-liver-fibrosis-severity.md)
   and a new [record of the report set](../../../docs/datasets/public/chinese-us-reports-li2024.md),
   with their entries in the list of public sources of the data catalog (epic 8). TASK-392 (the
   board task of this work) is In Progress and holds one step note per finished step.
6. **What this changes in Sections 2 and 6, and what is open.** Table 2 row 5(a): the set is on
   disk; its liver part has 3,577 images and 1,784 report numbers by file name, not 1,394
   records. Proposal 2 (download the new Kaggle set) is done except for its source. Proposal 3
   (count the liver reports that name hepatitis) has its download; the count waits for two
   answers of the user (unpacking the liver part; a word count by script). Proposal 4 (search
   Universe through the epic 2 index) is done for the discovery list: no hepatitis ultrasound
   project. Open plan steps of TASK-392: 9 (source and class names of the new Kaggle set), 10
   (one file per distinct content of the F0 to F4 set, and a split rule), 11 (unpack and count
   the liver reports, after the user's answers), 12 (follow the candidates of the hepatitis
   queries through the ultrasound check of
   [TASK-211](../../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md),
   the first index run of epic 2). Step 11 was done later the same day (second entry below).

### 2026-12-03, second entry: plan step 11, the liver part of the report set

The user answered "ok" to the three questions that followed the first entry: (1) unpack the liver
part of the report set of the PLA General Hospital (Table 2 row 5a) and update its record; (2)
let a script count the liver reports that contain a word of a list of five words, and print only
the counts; (3) delete the temporary file of the download tool and remove the working copy of
the merged records branch. Answer (2) is an exception, for this task, to point 5 (report text) of
[DEC-142](../../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md) (the epic 4 list
of disease-label sets), which says that agents count report files but do not read, quote or
summarise report text. No image was opened. No report text was shown, quoted or stored: the
script printed counts, and the names and kinds of the five fields of a report entry.

Table 6. Plan step 11 of TASK-392 (the board task of this work) on 2026-12-03, by part, with
results. n is given with each count.

| Part | What was done | Result | How checked |
|---|---|---|---|
| Unpack | The liver image folder and the liver report file were unpacked into a new folder beside the archive, with the system library libarchive | 3,578 files, 68,178,517 bytes: 3,577 images and one report file; 45.5 GiB stay free in the common box public folder | Size and CRC-32 of every file against the archive's own listing, while it was written and when read back from disk; first bytes of every image file |
| Structure of the liver report file | Read by script: groups, fields and image references | 1,394 report entries in three groups; two image references each; 2,784 of the 3,577 liver images have a report, 793 have none | Counts by script; every image reference names a file of the image folder |
| Word count | A script counted the entries whose findings text contains each of five words and one control word | Hepatitis 0, cirrhosis 0, fatty liver 0, diffuse 1, coarsened echo 2 (n = 1,394); the control word for liver is in all 1,394 | The control word; no entry holds white space that could split a word |
| Clean-up | The 164-byte temporary file of the download tool was deleted; the working copy of the merged records branch was removed | The set's folder holds the archive and the unpacked folder | Folder listing |

1. **The public liver reports do not name hepatitis.** Of the 1,394 report entries, 0 contain
   肝炎 (hepatitis), 0 contain 肝硬化 (cirrhosis), 0 contain 脂肪肝 (fatty liver), 1 contains 弥漫
   (diffuse) and 2 contain 回声增粗 (coarsened echo); 3 entries contain any of the five. The
   control word 肝 (liver) is in all 1,394, and no entry holds white space, so the matching
   works on this text. The three diagnosis words are absent from 1,394 reports of liver
   examinations of a hospital, and the file has one text field per entry, the findings. So the
   public file most likely holds what the doctor saw and not the diagnosis part of the report
   (my inference from the counts and from the name the authors' code uses for the field; no
   text was read). **Limits:** the five words are my own starting list, which no reader of
   Chinese ultrasound reports has checked; they were counted in simplified writing only; words
   that describe the liver texture in other terms (for example coarse, increased, fine or
   uneven) were not counted, because a wider list needs the user's yes.
2. **The report file explains the count difference of the first entry.** The file has three
   groups, the authors' own split: 975 train, 140 validation and 279 test entries (n = 1,394).
   That is the atlas's count [7] and one fewer than the paper's 1,395 liver patients [14]. An
   entry has a report number (unique), the findings text (not empty in any entry), two image
   references, a cluster label and the name of its group. Every reference names a file of the
   image folder and carries the entry's own report number. 1,394 of the folder's 1,784 report
   numbers have an entry; the other 390 report numbers (789 images) have no report in the
   file. 4 entries name the same file twice (the 4 report numbers with one image), and 4 third
   images of report numbers with an entry are not named. So 2,784 of the 3,577 liver images
   have a report, and 793 have none. No report number is in two groups.
3. **The cluster label is not a diagnosis.** It has 18 values with 19 to 356 entries each (the
   largest four: 356, 149, 133, 132). By the authors' public code on their GitHub page [14],
   read on 2026-12-03, it is most likely a cluster number of the report text made without
   supervision (word counts of the segmented text, a projection to two dimensions, K-means;
   the settings file gives 18 clusters for the liver), which the paper uses as guidance for its
   report generator (my reading of the code; the paper's text on this step was not re-read).
   What each cluster stands for is not known without the report text.
4. **Unpacking and integrity.** A short script used libarchive, as the archive test of the
   first entry did; no software was installed. It writes only into a new folder, writes
   regular files only and refuses unsafe paths. All 3,578 files have the size and the CRC-32 of
   the archive's listing, both while written and when read back; the folder holds no other
   file. By their first bytes the 3,577 images are JPEG files. The breast and thyroid parts and
   the small text file stay packed.
5. **What this changes in Sections 2 and 6, and what is open.** Table 2 row 5(a): the question
   in its "Relation" cell is answered for this set: no liver report names hepatitis, and 3 of
   1,394 contain a word for a diffuse change from the list. Proposal 3 is done with the
   starting list; its result is negative. Summary point 1 (no public ultrasound set with a
   hepatitis label) now also holds for this set. The set stays usable as 2,784 liver images
   with a findings text each, under the trust notes of its record. Open: whether a wider word
   list is counted (the user's decision, better with a reader of Chinese ultrasound reports);
   row 5(b) of Table 2 (the report set of the Union Hospital) is not downloaded; plan steps 9,
   10 and 12 of TASK-392 (the board task of this work). Row 5(b) and step 9 were looked at
   later the same day (third entry below).
6. **Records and board.** The
   [record of the report set](../../../docs/datasets/public/chinese-us-reports-li2024.md) is
   updated on the task's branch `claude/dev02/infra-t392-hepatitis-sets` of the code repo
   (pushed to the team's Gogs server; not merged into master on 2026-12-03, because the merge
   waits for the user's go-ahead): location of the unpacked liver part, structure of the liver
   report file, the word counts. The list of public sources of the data catalog (epic 8) names
   the unpacked folder on that branch, so after the merge the next ingest of public sets will
   register the 3,577 liver images. TASK-392 holds the step note of step 11 on the same branch.

### 2026-12-03, third entry: plan step 9 (source of the new Kaggle set) and the second report set

After the second entry, public pages were searched for the source of the new Kaggle set (Table 2
row 2), and the page of the second report set (Table 2 row 5b) was read. Nothing was downloaded
and no image was opened. Read: the Kaggle records and file lists of the uploader's other sets,
the code page of one hackathon participant [19], the open-access text of one study [20], the
page of the second report set [15], and the results of 5 web searches.

Table 7. Results of the source search for the new Kaggle set and of the access check of the
second report set, 2026-12-03. "What it rests on" says how sure each result is.

| Question | Result | What it rests on |
|---|---|---|
| Names of the 7 box classes of the liver lesion part | FFC, FFS, HCC, cyst, hemangioma, dysplastic, CCA | The class list on the code page of one participant [19]. Which class number carries which name is not stated there; the list order is likely, not verified |
| Origin of the liver lesion part | Probably the group of King Chulalongkorn Memorial Hospital, Bangkok [20] | My inference: its study names seven lesion types, of which five are in the participant's list and two are near; the uploader of the hackathon's detection data has a Kaggle display name in Thai script. No page of the organiser was found (3 web searches for the hackathon's name) |
| Origin of the fibrosis part | Not found | 1 web search; none of the uploader's four Kaggle sets has a description |
| Why 447 fibrosis images have no label row | Not explained | Their names have the same form as the others (24 hexadecimal characters) and carry no subject or group; none is a byte copy of a labelled image |
| Second report set, Union Hospital (Table 2 row 5b) | Not an open image set | Its IEEE DataPort page [15], read without a login: "Subscription Required", and one listed file of 13.5 kB (a document) |

1. **The 7 box classes have names, from a participant's page.** The page calls itself the
   winning solution of the liver ultrasound detection challenge of the iSquared Hackathon and
   lists the class labels FFC, FFS, HCC, cyst, hemangioma, dysplastic and CCA [19]. In my
   reading these are: a focal fatty change, focal fatty sparing, hepatocellular carcinoma, cyst,
   hemangioma, a dysplastic nodule and cholangiocarcinoma (the page does not spell them out). If
   the class numbers 0 to 6 follow the order of that list, the 8,709 boxes of the set are 962,
   1,806, 1,740, 1,358, 1,342, 626 and 875 in that order; this mapping is not verified.
2. **The liver lesion part probably comes from a hospital in Bangkok.** A study of King
   Chulalongkorn Memorial Hospital and Roi-et Hospital, Thailand, trained a detector for seven
   types of focal liver lesions: hepatocellular carcinoma, cholangiocarcinoma, focal fatty
   infiltration, focal fatty sparing, cyst, hemangioma and regenerative nodules, on 26,288
   images of 5,444 patients, of which 9,397 images show a lesion and 16,891 show none [20]. The
   Kaggle part has 14,448 images, 7,222 with boxes and 7,226 without (Section 8, point 3). The
   study states approval by its review board with consent waived, data without patient details,
   and data "available from the corresponding author on reasonable request" [20]. Nothing found
   says that this data was released for a contest, or under which terms; so origin and consent
   stay unconfirmed, and the low trust level of the set's record stands.
3. **The uploader posted four sets on one day.** All four were last updated on 2025-10-12 and
   have no description: the image set of Table 2 row 2 (4.3 GB), its label files, a smaller
   image set (377 MB) and one set named as data for EEG classification. That fits a contest
   with several tasks in October 2025. The smaller image set adds nothing: its 963 images all
   have a file of the same name and size in the fibrosis part already on disk (616 with a train
   row, 155 with a test row, 192 without a label row; from its Kaggle file list, not
   downloaded).
4. **The fibrosis part and its 447 images without a label row stay unexplained.** No study with
   these labels and views was found. The image names are 24 hexadecimal characters for labelled
   and unlabelled images alike (one unlabelled name is longer), and the subject numbers of the
   train file are not part of the names. The unlabelled images are not byte copies of labelled
   ones. They may be a part that the organiser held back (not known).
5. **The second report set is closed for now.** Row 5(b) of Table 2 named a set of 9,695 images
   in 4,109 examinations of the Union Hospital in Wuhan, with a CC BY 4.0 licence in its DOI
   record [15]. Its page on IEEE DataPort, read on 2026-12-03 without a login, marks it as a
   set that needs a subscription to IEEE DataPort, and lists a single file of 13.5 kB, a text
   document. So
   the images are not in the public record, or are behind the subscription; which of the two
   cannot be seen without a login. Its description speaks of "finalized Chinese diagnostic
   reports", so it may hold the diagnosis part that the first set lacks (not checked). The row
   of this set in the epic 4 census (the dataset list of the stage 1 study) still calls it
   open; that list is outside this task.
6. **What stays open of step 9.** The check that the images are B-mode needs a person or the
   ultrasound check of epic 2 (Roboflow Universe scraping), because no agent opens an image.
   Asking the uploader, the hackathon's organiser or the study's authors about origin and
   consent is the user's decision. The record of the set holds the results above on the task's
   branch `claude/dev02/infra-t392-hepatitis-sets` (not merged into master on 2026-12-03).
