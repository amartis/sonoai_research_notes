# 2026-12-01: book of liver ultrasound look-alikes (Claude)

Written by Claude (Fable 5.2) at the user's request: build a book (.md) with images that explains
liver ultrasound findings that look like a tumour or cancer but are not cancer, in comparison with
the cancers they imitate.

## What was made

- Book: [liver-cancer-mimics-ultrasound-book.md](../../literature/liver-cancer-mimics-ultrasound-book.md)
  (13 sections: five rules, an overview table, reference pictures of the three main liver cancers,
  then fat changes, benign tumours, nodules in cirrhosis, infection and inflammation, cysts, rare
  findings, normal structures and artifacts, a checklist, a short reading for the project's labels,
  limits, sources). 65 published figures, most shown side by side: not cancer on the left, a
  cancer of a similar look on the right.
- Figure index: [liver-cancer-mimics-ultrasound-figures/README.md](../../literature/liver-cancer-mimics-ultrasound-figures/README.md)
  (the 21 source articles with licences, and all 114 figure files: 64 as published, 50 single
  panels cut out of them).
- The figure files themselves are in the shared literature folder (the
  [DEC-107](../../decisions/DEC-107-literature-files-in-one-shared-folder.md) rule: literature
  files live in one shared folder), not in git.

## How

- Sources: 21 open-access articles found through the Europe PMC search of figure legends. Text and
  legends were read from each article's own file. Figures came from the public open-data store of
  PubMed Central.
- Every statement in the book carries its source, or the mark "(unverified)" when it is from
  memory, or "(my reading)" when it is my own conclusion.
- No project image, table or data root was used.

## What the user decided in this session

- The figure files may go to the shared literature folder, in a new folder of their own.
- Claude may open the downloaded public journal figures to check them against their legends. This
  was asked because the rule "never open images" in CLAUDE.md is written without the exception
  that point 5 of DEC-107 (literature files are not patient data) implies.

## Open

- No doctor has checked the book.
- No open figure was found for six look-alikes (caudate lobe, muscle slips of the diaphragm,
  Riedel lobe, liver bruise, liver infarct, scar areas in cirrhosis); they are text only and
  marked unverified.
- Nothing is committed yet.
