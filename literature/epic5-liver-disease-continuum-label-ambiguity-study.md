# Liver disease as a continuum, and what it means for labels and training: a literature study for epic 5 (liver hepatitis)

- Date: 2026-12-02. Written by Claude (Fable 5.2) at the user's request.
- For: research epic 5 (liver hepatitis; mission [DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md), an image-level hepatitis score on
  dataset version 261023; page [epic5-liver-hepatitis.md](../epics/epic5-liver-hepatitis.md)).
  The user calls the issue **sonai.HCPD**. The letters were not spelled out, and no earlier
  record uses the name.
- Trigger: a comment by the labeler lbld01 (handle as given by the user), quoted in Section 1.
- How: on 2026-12-02, 90 papers were looked up in public indexes (Europe PMC, arXiv, Crossref,
  OpenAlex, one journal page). For each, the title, authors, journal and year were checked
  against the index record. **Abstracts were read, not full papers**, with three exceptions
  whose full text was also searched by keyword: the steatosis ultrasound review [26], the 2024
  European guideline [2] and the 2023 naming statement [1]. Section 9 lists the 77 papers kept
  and one more cited through a project record, each with what was read. Every number is as
  the source's abstract states it, and none was reproduced. A statement without a checked
  source is marked "unverified". No paper was saved; nothing was written outside the session's
  temporary folder.
- Project facts are aggregates from committed records only (named where used). No table,
  image or per-sample record of the project was read.
- **Nothing is decided here.** Section 6 holds proposals for the epic 5 topic sessions. This is
  background, not clinical advice; anything that sets ground truth needs a doctor's
  confirmation ([docs/medical/README.md](../../docs/medical/README.md)).

Terms and abbreviations. **B-mode**: the ordinary grey-scale ultrasound image. **Steatosis**:
fat stored inside liver cells (fatty liver). **Steatohepatitis**: fat plus liver cell injury
and inflammation. **Fibrosis**: scar tissue; **cirrhosis** is its last stage. **Hepatoma**: the
project's label for hepatocellular carcinoma (**HCC**), the main liver cancer. **NAFLD** and
**NASH**: non-alcoholic fatty liver disease and non-alcoholic steatohepatitis, renamed in 2023
to **MASLD** and **MASH** (metabolic dysfunction-associated steatotic liver disease and
steatohepatitis) [1]. **METAVIR**: a biopsy scoring system with an activity grade and a
fibrosis stage F0 to F4. **CAP**: controlled attenuation parameter, a fat measurement of the
FibroScan device. **PDFF**: proton density fat fraction, the fat measurement of magnetic
resonance imaging (MRI). **Kappa**: agreement between two readings beyond chance (0 = chance,
1 = perfect). **ICC**: intraclass correlation coefficient, the same idea for graded scores.
**AUC**: area under the receiver operating characteristic curve. **Reader**: the person who
labels an image. **Choice pass** and **polygon pass**: the two labeling passes of 261023 that
DEC-139 (epic 5 mission) compares, a per-image choice and a drawn outline.

## 0. Summary

1. **The labeler's statement is supported.** Chronic liver disease is described by guidelines
   and reviews as one spectrum: steatosis, steatohepatitis, fibrosis, cirrhosis, liver cancer
   [2], [14], [20]. Biopsy scores cut this spectrum into a few ordered steps, pathologists
   disagree most on the inflammation step (kappa 0.45 against 0.84 for fibrosis [3]), and one
   scoring system has an explicit "borderline" class [3]. All four relations lbld01 listed have
   sources (Table 1).
2. **But it is not one line from A to B.** A liver has at least three separate properties at
   once: how much fat, how much inflammation, how much scar tissue. Fat and viral hepatitis
   often occur together: at least 30% of the hepatitis B or C patients in a cohort of 2,735
   biopsied patients had steatosis ([39]; derived in Table 2). So "between A and B" covers
   four different things: a position between two neighbouring grades,
   two diseases at once, a picture that cannot tell two diseases apart, and two readers who
   name it differently (Table 5).
3. **The user's opinion is also supported: there are more relations** (Table 2). The main
   ones: the arrows go backwards too (cirrhosis was gone after 5 years of treatment in 71 of
   96 patients [11]); fat can disappear in late disease [12]; liver cancer also arises without
   cirrhosis (about 13% of 1,500 cases in one cohort [22]); heart failure, bile duct disease
   and iron overload also end in cirrhosis [20], [24].
4. **On a B-mode image the ambiguity is larger than in pathology.** B-mode finds moderate to
   severe fat well (sensitivity 84.8%, specificity 93.6% [27]) but finds only 60.9% when any
   amount of fat counts [29], cannot see the inflammation part at all [33], and misses about
   half of severe fibrosis or cirrhosis by its best sign ([47]; derived in Section 3.5).
   Readers agree only moderately on fat grades (kappa 0.40 to 0.51 [36]; 0.21 to 0.23 in a
   second study [37]).
5. **Our own records show the same.** Of 376 regions the choice pass called hepatitis, the
   polygon pass drew a hepatitis outline in 37 (9.8%) but drew some diffuse liver disease in
   368 (97.9%) ([choice_polygon_check](../datasets/261023/choice_polygon_check.md)). The two
   passes agree that the liver is abnormal and disagree on the name.
6. **For training** (Section 5): treat fat as its own ordered output; treat hepatitis,
   precirrhosis and cirrhosis as neighbours on one scale; give an in-between sample the set of
   both names as its target, with the loss the project already has for allowed-class sets
   ([DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md), the epic 1 task definition); keep both passes' votes instead of dropping the
   sample; report the readers' own agreement next to the model's.
7. **First step, before any of that: ask lbld01 six questions** (Section 7). The proposals
   depend on what the hepatitis label meant to the readers, and no record says.

## 1. The question

The labeler lbld01 wrote (as passed on by the user, 2026-12-02):

> it should be considered that given an image, the diagnosis may not be strictly A or B. it can
> be between A and B. It's because disease progress. The progress relationship can be: acute
> hepatitis -> hepatitis; poisonous liver (look similar to steatosis) or steatosis -> hepatis;
> hepatitis -> hepatic cirrhosis; hepatic cirrhosis -> hepatoma

The user added that there may be more such relations, and asked for: the ultrasound view of
steatosis diagnosis; the pathology behind it; whether the statement has support; and, if so,
how model training should handle the continuity or ambiguity of disease labels.

The diffuse liver labels of 261023 are `hepatic_steatosis__0` to `__3`, `hepatitis`,
`hepatic_precirrhosis` and `hepatic_cirrhosis`; `hepatoma` is a spot label
([labels-261023](../../docs/labels-261023.md)). There is no label for acute hepatitis or for
toxic liver. The labels record no biopsy, blood test or clinical confirmation (DEC-139, epic 5
mission, context).

## 2. Pathology: what the diseases are and how they connect

### 2.1 Three properties, scored separately

A pathologist does not give a liver one name. Biopsy scoring systems give separate scores:

- **Fat (steatosis)**: grade 0 to 3 in the NAFLD scoring system [3]. Fatty liver is usually
  defined as fat in more than 5% of liver cells [50], [26]. The cut-offs between the higher
  grades (often quoted as 33% and 66%) were not checked here: unverified.
- **Injury and inflammation (the "-itis")**: lobular inflammation and cell ballooning in fatty
  liver disease [3], [4]; the activity grade in viral hepatitis, built from two kinds of cell
  death [5].
- **Scar tissue (fibrosis)**: stage 0 to 4, where 4 is cirrhosis [3], [4]. In fatty liver
  disease the stages follow where the scar is: around the central zone, then also portal, then
  bridging, then cirrhosis [4].

"Hepatitis" in the strict sense is the second property. Steatohepatitis is fat plus the second
property [2]. Cirrhosis is the end of the third. So steatosis, hepatitis and cirrhosis are not
three boxes of one drawer. They are high values on three different scales, and one liver has a
value on each.

### 2.2 Steatosis in a few lines

Steatosis is fat inside liver cells. The causes are metabolic (obesity, diabetes) [1], alcohol
[14], some drugs [15] and toxic substances [17], and hepatitis C of one type [2]. Since 2023
the umbrella term is steatotic liver disease; the cause decides the sub-name [1]. Fat alone
progresses slowly: in paired biopsies, fibrosis advanced by one stage in 14.3 years on average
with fat alone and in 7.1 years with steatohepatitis (11 studies, n = 411) [9]. What predicts
death is the fibrosis stage, not the inflammation score (229 patients followed for a mean of
26.4 years) [13]. Why fat changes the ultrasound picture is in Section 3.1.

### 2.3 The relations lbld01 listed

| Relation (lbld01) | Supported? | Evidence | What to add |
|---|---|---|---|
| Acute hepatitis to (chronic) hepatitis | Yes, for some causes | After acute hepatitis C about 26% clear the virus (95% CI 22-29%; 31 studies, n = 675), so about three in four stay infected [19]. After hepatitis B infection 28.8% of children aged four or less became chronic carriers, against 7.7% of adults of 30 or more (n = 188) [18]. | Most adult acute hepatitis B resolves. The acute and the chronic picture differ on ultrasound (Section 3.4). |
| Toxic liver ("looks like steatosis") or steatosis to hepatitis | Yes | Drugs such as amiodarone, methotrexate, tamoxifen, valproate and steroids cause steatosis and steatohepatitis [15], [2]. Industrial chemicals cause a fatty liver disease "pathologically similar" to the alcoholic and the metabolic kind [17]; 80% of 25 highly exposed vinyl chloride workers had steatohepatitis [16]. Fatty liver from alcohol can progress to steatohepatitis [14]; the metabolic kind likewise [2], [9]. | Toxic fatty liver **is** steatosis, with another cause. An image cannot show the cause. Drug-related fat is "mostly" the small-droplet kind [2], which ultrasound finds poorly (sensitivity 43% [29]). |
| Hepatitis to cirrhosis | Yes | "Cirrhosis develops after a long period of inflammation that results in replacement of the healthy liver parenchyma with fibrotic tissue and regenerative nodules" [20]. | The path runs through the fibrosis stages 1 to 3. The project's `hepatic_precirrhosis` sits there ([DEC-033](../decisions/DEC-033-precirrhosis-as-middle-grade-of-cirrhosis-task.md), the proposed decision on precirrhosis as a middle grade). |
| Cirrhosis to hepatoma | Yes | Five-year cumulative incidence of liver cancer in cirrhosis: 17% to 30% with hepatitis C, 10% to 15% with hepatitis B, 8% with alcohol [21]. | Not only from cirrhosis: about 13% of 1,500 liver cancers arose without cirrhosis, more often with fatty liver disease [22]. |

Table 1. The four progress relations named by the labeler lbld01, each with the checked
evidence. "Supported" means a guideline, review or cohort study describes the step; it does
not mean every patient takes it.

### 2.4 More relations

| Relation | Evidence | Why it matters for labels |
|---|---|---|
| The steps also go backwards | After 5 years of antiviral treatment, 71 of 96 patients with cirrhosis no longer had it, and 176 of 348 had less fibrosis [11]. With 10% weight loss or more, steatohepatitis resolved in 90% and fibrosis regressed in 45% (n = 293, 52 weeks) [10]. In paired biopsies 22.3% improved [9]. | "Progress" is an order of states, not a one-way road. A treated liver can sit between two states on its way back. |
| Fat fades in late disease | Advanced fibrosis in steatohepatitis "is often accompanied by a reduction in hepatic fat to the point of complete fat loss" [12]. | Fat grade and cirrhosis are not one scale: a cirrhotic liver may show little fat. |
| Fat and viral hepatitis together | 49% of 2,735 biopsied patients had steatosis of grade 1 or more; 73% of the cohort had hepatitis B or C [39]. So at least 30% of the viral hepatitis patients had steatosis (my arithmetic: even if all of the other 27% had it, 22 points of the 49 come from the 73%). | Two labels can both be right on one image. |
| Alcohol: fatty liver, steatohepatitis, fibrosis and cirrhosis, sometimes cancer; alcoholic hepatitis as an acute episode on top | [14] | An acute flare can sit on any chronic stage. |
| Other roads to cirrhosis: autoimmune and bile duct diseases, iron or copper overload [20]; long-standing heart failure (congestion, then fibrosis, then "cardiac cirrhosis"), where inflammation "seems to play no role" [24] | [20], [24] | Cirrhosis without a hepatitis stage exists. 261023 has a sign label for congested liver veins but no congestion disease label ([labels-261023](../../docs/labels-261023.md)). |
| Cirrhosis: compensated, then decompensated (ascites and other complications) | [20] | 261023 has ascites labels. In cirrhosis, ascites marks the late stage; it also has other causes, which the sources here do not cover. |
| Inside a cirrhotic liver: precursor nodules "that eventually may transform into overt HCC" | [23] | The spot labels of epic 3 (spot liver diseases) have their own continuum; see the project's note on liver look-alikes ([liver-cancer-mimics-ultrasound-book.md](liver-cancer-mimics-ultrasound-book.md)). |

Table 2. Relations between liver diseases beyond the four of Table 1, found in this study.
The list is not complete; it holds what the checked sources state.

**Diagram 1: the relations of Tables 1 and 2 in one picture. Read it as a map of states, not as a timeline; `<-->` marks a step that also goes backwards.**

```
CAUSES                        WHAT THE LIVER SHOWS (one liver has a value on each scale)

metabolic, alcohol,           FAT SCALE      none <--> mild <--> moderate <--> severe
drugs, toxic substances --->                 (can fade again in cirrhosis)
                                                   |
                                                   v   fat plus injury = steatohepatitis
viral B and C,                INJURY SCALE   none <--> mild <--> marked inflammation
autoimmune              --->  (the "-itis")  (chronic hepatitis when it lasts)
  acute hepatitis: many                            |
  resolve, some persist                            v   long inflammation leaves scar
                              SCAR SCALE     none <--> fibrosis 1 to 3 <--> cirrhosis ---> decompensation (ascites)
heart failure, bile duct                               ("precirrhosis")         |
disease, iron overload  --->  (scar with little inflammation)                   +---> precursor nodule ---> hepatoma

ALSO   hepatoma without cirrhosis (about 13% of cases in one cohort)
       an acute flare (acute or alcoholic hepatitis) can sit on any chronic state
```

### 2.5 The reference standard is itself graded and uncertain

- **Pathologists disagree, most on inflammation.** Agreement between pathologists (weighted
  kappa, 32 adult cases) was 0.84 for fibrosis, 0.79 for steatosis, 0.56 for cell injury and
  0.45 for lobular inflammation; 0.61 for the diagnosis class, which had three values: "NASH",
  "borderline" and "not NASH" [3]. In viral hepatitis, 10 pathologists agreed well on
  cirrhosis, fibrosis and steatosis, and only moderately on disease activity [6].
- **One biopsy is one sample.** Two samples of the same liver differed by one fibrosis stage or
  more in 41% of 51 patients [7]. Only 65% of 15 mm biopsies gave the right stage [8].
- **Compensated cirrhosis has no hard border.** A study of 212 patients concluded that
  "neither percutaneous liver biopsy nor ultrasonography can be assumed to be the definitive
  criterion for the diagnosis of compensated cirrhosis" [48]. Clinical practice now groups
  severe fibrosis and cirrhosis without symptoms under one name (compensated advanced chronic
  liver disease), as DEC-033 (the proposed decision on precirrhosis) already records with its
  source; that source was not read again here.

My reading: the stages are a few ordered steps laid over gradual processes. The step borders
are conventions, and even the best reference cannot place a liver near a border reliably.

## 3. Ultrasound: what a B-mode image can and cannot show

### 3.1 Steatosis: signs, grades, accuracy

**Signs.** A fatty liver looks brighter than the kidney beside it, the deep part of the liver
and the diaphragm fade, and the walls of the vessels blur. The usual grades: mild, a slight
rise in brightness with the diaphragm and portal vein walls still clear; moderate, a moderate
rise with both slightly impaired; severe, a marked rise with poor or no view of the portal
vein walls, the diaphragm and the back of the right lobe [26]. Quantitative ultrasound
measures the physical properties behind these signs: the backscatter coefficient, the
attenuation coefficient and the speed of sound [26], [40], [41]. That fat droplets cause the
extra scatter and attenuation is standard teaching, unverified here.

**Scores.** Two scores add the signs up: one from 0 to 6 [34] and one from 2 to 8 [35].

| Question | Result | Source |
|---|---|---|
| Moderate to severe fat, against biopsy | Sensitivity 84.8% (95% CI 79.5-88.9), specificity 93.6% (87.2-97.0), AUC 0.93; 49 studies, n = 4,720 | [27] |
| Any fat, against biopsy | Sensitivity 60.9%, specificity 100%; n = 73. With 20% fat or more: 100% and 90% | [29] |
| Any fat; fat of 30% or more | Bright liver: 64% and 97%; 91% and 93%; n = 235 | [30] |
| Across biopsy cut-offs | Sensitivity 73.3% to 90.5%, specificity 69.6% to 85.2%; 46 studies | [28] |
| Small-droplet fat | Sensitivity 43%, specificity 73% | [29] |
| When advanced fibrosis is present | AUC of ultrasound for fat 58.2%, against 86.4% without fibrosis (a study of 726 people, as cited in the review; the study itself was not read) | [26] |

Table 3. Accuracy of B-mode ultrasound for liver fat, with biopsy as the reference (the last
row used a statistical reference, latent class analysis). B-mode is good for clear fat, weak
for mild fat, and worse when the liver is also fibrotic.

### 3.2 Readers do not agree on the grade

- Three radiologists, 168 patients, four grades: agreement on fat present or not 72% (kappa
  0.43) between readers and 76% (kappa 0.54) for the same reader a month later; on the grade
  47% to 59% (kappa 0.40 to 0.51) between readers and 55% to 68% (kappa 0.51 to 0.63) for the
  same reader [36].
- Two radiologists, 113 patients, four grades: 39% and 40% between readers (kappa 0.21 and
  0.23); 51% and 68% for the same reader (kappa 0.36 and 0.59) [37].
- Eight readers, 45 patients, eight signs: agreement between readers per sign from ICC 0.014 to
  0.561 [38].
- A meta-analysis found kappa from 0.44 to 1.00 between readers across studies [27], and one
  score reached 0.95 [34]. So agreement depends on the protocol.

A reader who grades the same image twice changes the grade in roughly one case in three to
one in two [36], [37]. This is the size of the "between two grades" effect for steatosis.

### 3.3 What B-mode cannot separate

- **Steatohepatitis from plain fat.** "None of the radiological features distinguished between
  NASH and other types of NAFLD"; no method saw ballooning or fibrosis; only the amount of fat
  showed (ultrasound, CT and MRI against biopsy) [33].
- **Fat from fibrosis, by brightness.** The sources disagree. Two studies found brightness
  tied to fat only, not to fibrosis (n = 235 and n = 165); in the second, brightness was
  normal in 4 of 6 patients with cirrhosis [30], [31]. Older work described a brighter liver in
  chronic hepatitis [42] and detected fibrosis with 57% sensitivity [32].
- **The cause of the fat** (metabolic, alcohol, drug, toxic): not an image property (Table 1).

### 3.4 Hepatitis on ultrasound

- **Acute hepatitis.** A 1980 study described a darker liver with bright portal vein walls
  [42]. A study of 791 patients found "no specific patterns": the bright-wall sign was seen in
  32.2% of patients and in 30.9% of 97 healthy people [43]. A review states: "Sonography is of
  limited usefulness in acute hepatitis" [44].
- **Chronic hepatitis.** Described signs: a brighter liver with fewer visible portal vein walls
  [42]. In 225 patients the signs that tracked inflammation (portal vein flow speed,
  smoothness of the gallbladder wall) differed from those that tracked fibrosis (liver
  surface, texture of the liver, thickness of the gallbladder wall) [45]. Routine ultrasound
  was not a sensitive test for early fibrosis: accuracy 56% to 66% across the fibrosis stages
  in 156 patients [46].
- **In 261023** the sign labels linked to `hepatitis` are a coarse liver texture, uneven
  particles and a thick gallbladder wall, and each of them is also linked to cirrhosis
  ([labels-261023](../../docs/labels-261023.md)). So, by the project's own sign list, a
  reader's hepatitis and a reader's cirrhosis share their signs.

My reading: inflammation itself is close to invisible on B-mode. A reader who labels
"hepatitis" from an image most likely means "the liver texture is abnormal, but the signs of
cirrhosis are not there (yet)". That is a point on the scar scale, before cirrhosis. This is
an assumption; question 1 of Section 7 checks it.

### 3.5 Cirrhosis and hepatoma

- The best single sign of severe fibrosis or cirrhosis is a nodular liver surface: specificity
  95%, positive likelihood ratio 11.6, negative 0.51 (n = 300) [47]. From the specificity and
  the negative ratio, the sensitivity is about 52% (my arithmetic: 1 - 0.51 x 0.95).
- A score of surface and portal flow was right for cirrhosis in 82.2% of 212 patients. Of 32
  patients called cirrhotic on ultrasound but not on biopsy, 8 showed signs of cirrhosis within
  6 months [48]: some "errors" were early calls.
- Five radiologists reading B-mode images for cirrhosis reached AUC 0.656 to 0.816 [52].
- Ultrasound finds 84% of liver cancers in cirrhosis at any stage and 47% at an early stage
  (32 studies, n = 13,367) [49].

### 3.6 Quantitative measurements show the scale is continuous

CAP gives fat in decibels per metre. Its best cut-offs for "any fat" and "more than grade 1"
are 248 and 268, only 20 apart, with AUC 0.82 and 0.87 (n = 2,735) [39], and "there is an
overlap between consecutive grade" [26]. MRI gives a fat fraction in percent [51]. Models
trained against such references predict a number, not a class: correlation 0.78 with the
biopsy fat level [50] and 0.85 with the MRI fat fraction [51]. The grades are bins on a
continuous quantity.

## 4. Verdict on the statement

| Claim | Verdict | Basis |
|---|---|---|
| A diagnosis on an image may lie between A and B | **Supported** | Stages are ordered steps on gradual processes (2.5); readers differ by a grade in a third to a half of repeat readings (3.2); the border between chronic hepatitis and compensated cirrhosis has no definitive test [48]. |
| The reason is disease progress | **Partly.** Progress is one of four reasons | Also: two diseases at once (2.4), a picture that cannot tell them apart (3.3, 3.4), and reader habit (3.2). Table 5 separates them. |
| The four relations | **Supported** (Table 1) | With limits: acute hepatitis becomes chronic only for some causes; liver cancer also arises without cirrhosis. |
| There are more relations (the user) | **Supported** (Table 2) | Backward steps, fat fading, other roads to cirrhosis, nodules to cancer. |

Table 4. Verdict on the labeler's statement and the user's addition.

**What the project's records add.** Hepatitis has the lowest agreement between the choice pass
and the polygon pass of all labels: kappa 0.055 (both 37, choice only 335, polygon only 108;
[labeling_qa_measures](../datasets/261023/labeling_qa_measures.md)). Yet in 368 of 376 regions
(97.9%; exploratory, no interval) that the choice pass called hepatitis, the polygon pass drew
hepatitis, cirrhosis, precirrhosis or steatosis
([choice_polygon_check](../datasets/261023/choice_polygon_check.md)). The disagreement is
about the name of a diffuse change, not about its presence. That is what Sections 2 and 3
predict. Which other name the polygon pass used is not in a record yet; the co-label count of
[TASK-331](../../backlog/tasks/task-331%20-%20Epic-5-hepatitis-count-on-261023-positives-negatives-and-left-out-samples-the-two-labeling-passes-disagree-per-datasource-group-labeling-project-and-policy-co-labels-with-other-diffuse-diseases-dataset-record-DEC-139.md) (epic 5 hepatitis count, To Do) will show it.

## 5. How training can handle continuity and ambiguity

### 5.1 Four kinds of "between", four tools

| Kind of "between A and B" | Liver example | What the target should say | Tool |
|---|---|---|---|
| 1. A position between two neighbouring grades of one scale | Fat between grade 1 and 2; scar between hepatitis and cirrhosis | An order: a near miss costs less than a far one | Ordinal targets [54]-[56]; soft targets spread over neighbours [57], [60]; outputs forced to one peak [58]; partial credit in the score [77] |
| 2. Two diseases at once, on different scales | Fatty liver with chronic hepatitis; cirrhosis with hepatoma | Both are positive | One output per scale (multi-label), not one softmax over all diseases |
| 3. The image cannot tell which | Coarse liver: late hepatitis or early cirrhosis; fat from drugs or from diet | A set of candidate names, or only their common parent ("diffuse change") | Candidate-set (partial-label) loss [61]-[63]; label hierarchy [65]; the project's allowed-class sets (DEC-066, epic 1 task definition) |
| 4. Readers name it differently | The choice pass says hepatitis, the polygon pass draws cirrhosis | Both votes, kept | Soft labels from the votes [59], [66]-[68]; a model per reader [69]-[71]; a second output that predicts disagreement [72]; an agreed reference for a test subset [73] |

Table 5. The four meanings of "between A and B" and the training tool that fits each. Kinds 1
and 3 are what lbld01 described; kinds 2 and 4 look the same in the data but need other tools.

### 5.2 The methods, with their evidence

**Ordinal targets (kind 1).** A grade scale with K steps becomes K-1 yes/no questions ("is the
grade above k?") [53] (title and authors checked, content from memory), [54]. Two refinements
make the K-1 answers consistent with each other: shared weights [55], or conditional training
sets [56]. A simpler route keeps the usual softmax and replaces the one-hot target by a soft
one that gives the neighbours some weight, by a distance penalty [57] or as a "label
distribution" [59], [60]; the second "help[s] prevent the network from over-fitting even when
the training set is small" [60]. All of this evidence is from age estimation and similar
tasks, not from liver ultrasound. For liver ultrasound, one model merged the two middle
fibrosis stages into one class (F0, F1, F2-3, F4) and reached AUC 0.857 for cirrhosis on an
external test set, above five radiologists (0.656 to 0.816) [52]: merging neighbours is a
third, crude route.

**Candidate sets (kind 3).** In partial-label learning each training sample has a set of
candidate labels, one of which is true [61]. The simplest loss rewards probability mass
anywhere inside the set; this is the project's allowed-class loss (DEC-066 rule 4). Later
methods are proven consistent [62] or let the model settle on one candidate during training
[63]. A large chest X-ray dataset met the same problem with "uncertain" labels from reports
and found that "different uncertainty approaches are useful for different pathologies" [64].
A method that ranked first on that dataset's leaderboard at its time combined the
dependencies between labels (a hierarchy) with smoothed targets for uncertain samples [65].
So there is no single best rule: it is tested per label.

**Keeping the readers' votes (kind 4).** Training on the full distribution of human labels
improved generalisation to shifted test sets [67]. A benchmark of ten datasets concluded
"that one annotation is not enough" and that hard labels "can not capture the ambiguity of
the data and this might lead to the common issue of overconfident models" [68]. Modelling each reader and then combining them improved diabetic retinopathy grading
[69]; a reader's confusion pattern can be estimated "even with a single label available per
image" [70]; modelling raters and consensus jointly beat predicting the consensus alone [71].
A model can also be trained to predict where doctors will disagree, to flag cases for a second
opinion [72]. Label smoothing, the plain version of soft targets, improves calibration [75].
A review of label noise in medical imaging is [74].

**Evaluation.** A survey of learning from disagreement concludes that without a gold standard
"it is still essential to reach a consensus on how to evaluate models" [66]. In diabetic
retinopathy, a small set of images with an adjudicated consensus grade, used for tuning,
together with higher-resolution input raised the AUC for moderate or worse disease from 0.934
to 0.986 [73]. Agreement there was measured with weighted kappa, which counts a near miss as
a smaller error than a far one [73], [77]. Modern networks are over-confident unless
calibrated; temperature scaling is the simple fix [76].

### 5.3 What the project already has

| Building block | Where | Covers |
|---|---|---|
| States positive, negative, unknown per sample and label; unknown gives no loss | Presence policies ([DEC-060](../decisions/DEC-060-first-presence-policies-of-261023.md), first presence policies of 261023) | Leaves ambiguous samples out |
| Contested labels are unknown and reported apart | [DEC-103](../decisions/DEC-103-epic3-negatives-and-contested-labels.md) (epic 3 negatives and contested labels) rules 4 and 5; DEC-139 (epic 5 mission) rule 4 | Kind 4, by exclusion |
| Allowed-class set per pixel with the loss -log of the summed probability of the set | DEC-066 (epic 1 task definition) rules 3 and 4; reused in [DEC-110](../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md) (epic 3 task form) | Kind 3, for pixels |
| Ordinal scoring of steatosis grades: exact 1.0, one step off 0.5 | [DEC-006](../decisions/DEC-006-losses-optim-tracking.md) (losses, optimiser and tracking) | Kind 1, in the score. Whether any loss is ordinal was not checked. |
| State `positive_grade_mismatch` when two gradings differ by one grade | DEC-060 section 3 | Kind 1 and 4, recorded |
| Precirrhosis as the middle of three ordered grades | DEC-033 (proposed, not accepted) | Kind 1, for the scar scale |

Table 6. Parts of the project that already deal with ambiguous labels. Missing: candidate sets
at image level across the diffuse diseases; an ordinal loss; the two passes kept as two votes;
the readers' own agreement as a reference line in reports.

## 6. Proposals for epic 5 (nothing decided)

Each proposal names the open topic it belongs to. Those that depart from DEC-139 (epic 5
mission) need a new decision by the user.

1. **Ask lbld01 first** (Section 7). Cheap, and the answers decide between the proposals below.
2. **Read the co-label count of TASK-331 (epic 5 hepatitis count) with this study in mind.**
   The task already counts co-labels with other diffuse diseases. If most disagreeing samples
   carry cirrhosis, precirrhosis or steatosis from the other pass, they are in-between cases,
   not errors. No new table is needed for this.
3. **Model task definition ([TASK-333](../../backlog/tasks/task-333%20-%20Decide-epic-5-model-task-definition-target-form-image-level-head-pixel-target-read-as-an-image-score-as-in-epic-3-or-both-a-side-class-beside-hepatitis-targets-of-positives-without-a-polygon-DEC-139.md), the decision task of that topic): test a scale with
   candidate sets against the binary target.** Candidate A, as DEC-139 has it: hepatitis yes or
   no, disagreeing samples left out. Candidate B: one softmax over none, hepatitis,
   precirrhosis, cirrhosis; a sample on which the two passes gave two different names gets both
   names as its allowed set; the loss is the one of DEC-066 rule 4, applied per image. In both,
   the steatosis grade is a separate output, because fat is another scale (2.1) and co-occurs
   (Table 2). My recommendation: run B beside A. Reasons: B trains on the contested samples
   (441 contested positives against 336 clear ones under strict_v1; Table 1 of
   [DIS-077](../discussions/DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md),
   the epic 5 mission discussion) instead of dropping them; its loss exists; it answers the
   open question of a side class (cirrhosis and precirrhosis as neighbours, not as an unrelated
   extra). A would win if lbld01 says the readers used "hepatitis" for a distinct picture, not
   for a point before cirrhosis. B departs from rule 4 of DEC-139 (disagreeing samples are left
   out); rule 2 of DEC-139 leaves the side classes to this topic.
4. **I think rule 4 of DEC-139 (disagreeing samples are left out) should be looked at again for
   training.** The evidence of Section 4 says these samples are the in-between cases, and they
   are the only supervision at the border. For validation and test, leaving them out is
   defensible, but then the result holds for clear cases only (DEC-103, epic 3 negatives,
   states the same for epic 3).
5. **Dataset preparation ([TASK-334](../../backlog/tasks/task-334%20-%20Decide-epic-5-dataset-preparation-and-splitting-label-policies-and-their-order-which-negatives-count-and-their-report-parts-input-size-and-resize-mode-split-by-whole-datasource-groups-with-its-limits-reuse-of-the-epic-3-test-groups-DEC-139.md)): do not treat a cirrhosis-positive, hepatitis-negative
   sample as a clean negative.** By pathology, cirrhosis follows long inflammation [20], and by
   the project's sign list the two share their signs (3.4). Report negatives in parts, as
   DEC-103 rule 2 does for epic 3: no diffuse disease; steatosis only; precirrhosis or
   cirrhosis; not known.
6. **Metrics ([TASK-335](../../backlog/tasks/task-335%20-%20Decide-epic-5-metrics-image-score-threshold-rule-final-bar-values-and-a-specificity-bar-on-cirrhosis-or-steatosis-negatives-intervals-over-groups-checkpoint-selection-per-sample-record-DEC-139.md)):** (a) report the agreement between the two passes on the same samples
   beside the model's agreement with each pass; a bar far above the readers' own agreement only
   holds on the agreed subset, and the claim should say so. (b) For false positives, report
   which diffuse label they carry: a cirrhotic liver flagged as hepatitis is a neighbour error.
   Whether it still fails the bar is the user's decision; epic 3 needed the opposite (DEC-103
   rule 3, an own specificity bar on cirrhosis negatives). (c) A check that needs no new labels: if the continuum reading is right, the
   model's scores on the left-out disagreeing samples lie between those of clear negatives and
   clear positives. (d) If the score is shown to readers as a degree, check calibration [76].
7. **Later labeling: let the reader say "between".** One answer per scale (fat 0 to 3; chronic
   change: none, hepatitis, precirrhosis, cirrhosis, cannot tell) and a "between this and the
   next" tick. A doctor's third reading of a test subset in this form would give a reference
   with stated doubt [73]. It would come as new tables; existing tables are never changed
   ([DEC-053](../decisions/DEC-053-table-naming-and-preservation.md), table naming and preservation).
8. **What I would not do: one line from acute hepatitis to hepatoma as a single ordered
   label.** Fat is a separate scale and can fade [12]; hepatoma is a lesion on top of the
   diffuse state and also arises without cirrhosis [22]; acute hepatitis looks different and is
   often invisible [43].

**Open question on scope.** Epic 6 (hepatic steatosis; mission [DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md), accepted 2026-12-02)
has a topic on grading variability. Sections 3.1, 3.2, 3.6 and 5 of this study serve it too.
The epic 5 page names no relation to epic 6, so nothing was done there.

## 7. Questions for lbld01

1. On an image you labelled `hepatitis`, which signs made you choose it (texture, brightness,
   portal vein walls, gallbladder wall, liver size or edge)?
2. Did you use `hepatitis` for acute hepatitis, chronic hepatitis, or both? Can you tell them
   apart on one image?
3. For one image, is this the order you have in mind: normal, hepatitis, precirrhosis,
   cirrhosis? Is steatosis on the same line or a separate judgement?
4. When an image was between two diagnoses, what did you mark in the past: both, the more
   severe, the less severe, or nothing? What would you like to be able to mark?
5. "Poisonous liver": does it differ from steatosis on the image? Does it need its own label?
6. Which relations are missing from your list and from Table 2 of this note?

## 8. Limits

- Abstracts only, except three papers whose full text was searched by keyword. A paper's
  details may qualify its abstract. One source [53] was used from memory beyond its index
  record and is marked; one [78] is cited through a project record.
- The medical studies describe patients and whole examinations, with biopsy as reference. Our
  labels are a reader's judgement on single images with no reference. The size of an effect
  does not carry over; the direction does.
- Several accuracy studies are old (1980 to 2009), on older machines.
- The method papers are mostly from age estimation and natural images. None shows a gain on
  liver ultrasound labels like ours; each proposal of Section 6 is a hypothesis to test.
- What the readers of 261023 meant by `hepatitis` is unknown. Sections 3.4 and 6 rest on an
  assumption that question 1 of Section 7 can settle.
- The search was the author's choice of topics, not a systematic review. Elastography (the
  standard non-invasive test for fibrosis) is left out, because 261023 is B-mode only.

## 9. Sources

Each entry: its number within the group, then in bold the number cited in the text.

Read: A = abstract; F = full text searched by keyword; M = index record only (title, authors,
venue). All were looked up on 2026-12-02.

**Pathology and natural history**

1. **[1]** Rinella ME et al. A multisociety Delphi consensus statement on new fatty liver disease nomenclature. *Hepatology* 2023;78:1966-1986. [doi:10.1097/HEP.0000000000000520](https://doi.org/10.1097/HEP.0000000000000520). A, F.
2. **[2]** EASL, EASD, EASO. Clinical Practice Guidelines on the management of metabolic dysfunction-associated steatotic liver disease (MASLD). *Obes Facts* 2024;17:374-444, [doi:10.1159/000539371](https://doi.org/10.1159/000539371) (full version, F); summary in *Diabetologia* 2024;67:2375-2392, [doi:10.1007/s00125-024-06196-3](https://doi.org/10.1007/s00125-024-06196-3) (A, F).
3. **[3]** Kleiner DE et al. Design and validation of a histological scoring system for nonalcoholic fatty liver disease. *Hepatology* 2005;41:1313-1321. [doi:10.1002/hep.20701](https://doi.org/10.1002/hep.20701). A.
4. **[4]** Brunt EM et al. Nonalcoholic steatohepatitis: a proposal for grading and staging the histological lesions. *Am J Gastroenterol* 1999;94:2467-2474. [doi:10.1111/j.1572-0241.1999.01377.x](https://doi.org/10.1111/j.1572-0241.1999.01377.x). A.
5. **[5]** Bedossa P, Poynard T. An algorithm for the grading of activity in chronic hepatitis C. *Hepatology* 1996;24:289-293. [doi:10.1002/hep.510240201](https://doi.org/10.1002/hep.510240201). A.
6. **[6]** The French METAVIR Cooperative Study Group. Intraobserver and interobserver variations in liver biopsy interpretation in patients with chronic hepatitis C. *Hepatology* 1994;20:15-20. [PMID 8020885](https://europepmc.org/article/MED/8020885). A (truncated at 250 words in the index).
7. **[7]** Ratziu V et al. Sampling variability of liver biopsy in nonalcoholic fatty liver disease. *Gastroenterology* 2005;128:1898-1906. [doi:10.1053/j.gastro.2005.03.084](https://doi.org/10.1053/j.gastro.2005.03.084). A.
8. **[8]** Bedossa P, Dargère D, Paradis V. Sampling variability of liver fibrosis in chronic hepatitis C. *Hepatology* 2003;38:1449-1457. [doi:10.1016/j.hep.2003.09.022](https://doi.org/10.1016/j.hep.2003.09.022). A.
9. **[9]** Singh S et al. Fibrosis progression in nonalcoholic fatty liver vs nonalcoholic steatohepatitis: a systematic review and meta-analysis of paired-biopsy studies. *Clin Gastroenterol Hepatol* 2015;13:643-654. [doi:10.1016/j.cgh.2014.04.014](https://doi.org/10.1016/j.cgh.2014.04.014). A.
10. **[10]** Vilar-Gomez E et al. Weight loss through lifestyle modification significantly reduces features of nonalcoholic steatohepatitis. *Gastroenterology* 2015;149:367-378. [doi:10.1053/j.gastro.2015.04.005](https://doi.org/10.1053/j.gastro.2015.04.005). A.
11. **[11]** Marcellin P et al. Regression of cirrhosis during treatment with tenofovir disoproxil fumarate for chronic hepatitis B: a 5-year open-label follow-up study. *Lancet* 2013;381:468-475. [doi:10.1016/S0140-6736(12)61425-1](https://doi.org/10.1016/S0140-6736(12)61425-1). A.
12. **[12]** van der Poorten D et al. Hepatic fat loss in advanced nonalcoholic steatohepatitis: are alterations in serum adiponectin the cause? *Hepatology* 2013;57:2180-2188. [doi:10.1002/hep.26072](https://doi.org/10.1002/hep.26072). A.
13. **[13]** Ekstedt M et al. Fibrosis stage is the strongest predictor for disease-specific mortality in NAFLD after up to 33 years of follow-up. *Hepatology* 2015;61:1547-1554. [doi:10.1002/hep.27368](https://doi.org/10.1002/hep.27368). A.
14. **[14]** Seitz HK et al. Alcoholic liver disease. *Nat Rev Dis Primers* 2018;4:16. [doi:10.1038/s41572-018-0014-7](https://doi.org/10.1038/s41572-018-0014-7). A.
15. **[15]** Rabinowich L, Shibolet O. Drug induced steatohepatitis: an uncommon culprit of a common disease. *Biomed Res Int* 2015;2015:168905. [doi:10.1155/2015/168905](https://doi.org/10.1155/2015/168905). A.
16. **[16]** Cave M et al. Toxicant-associated steatohepatitis in vinyl chloride workers. *Hepatology* 2010;51:474-481. [doi:10.1002/hep.23321](https://doi.org/10.1002/hep.23321). A.
17. **[17]** Wahlang B et al. Toxicant-associated steatohepatitis. *Toxicol Pathol* 2013;41:343-360. [doi:10.1177/0192623312468517](https://doi.org/10.1177/0192623312468517). A.
18. **[18]** McMahon BJ et al. Acute hepatitis B virus infection: relation of age to the clinical expression of disease and subsequent development of the carrier state. *J Infect Dis* 1985;151:599-603. [doi:10.1093/infdis/151.4.599](https://doi.org/10.1093/infdis/151.4.599). A.
19. **[19]** Micallef JM, Kaldor JM, Dore GJ. Spontaneous viral clearance following acute hepatitis C infection: a systematic review of longitudinal studies. *J Viral Hepat* 2006;13:34-41. [doi:10.1111/j.1365-2893.2005.00651.x](https://doi.org/10.1111/j.1365-2893.2005.00651.x). A.
20. **[20]** Ginès P et al. Liver cirrhosis. *Lancet* 2021;398:1359-1376. [doi:10.1016/S0140-6736(21)01374-X](https://doi.org/10.1016/S0140-6736(21)01374-X). A.
21. **[21]** Fattovich G et al. Hepatocellular carcinoma in cirrhosis: incidence and risk factors. *Gastroenterology* 2004;127(5 Suppl 1):S35-S50. [doi:10.1053/j.gastro.2004.09.014](https://doi.org/10.1053/j.gastro.2004.09.014). A.
22. **[22]** Mittal S et al. Hepatocellular carcinoma in the absence of cirrhosis in United States veterans is associated with nonalcoholic fatty liver disease. *Clin Gastroenterol Hepatol* 2016;14:124-131. [doi:10.1016/j.cgh.2015.07.019](https://doi.org/10.1016/j.cgh.2015.07.019). A.
23. **[23]** Choi JY, Lee JM, Sirlin CB. CT and MR imaging diagnosis and staging of hepatocellular carcinoma: part I. Development, growth, and spread: key pathologic and imaging aspects. *Radiology* 2014;272:635-654. [doi:10.1148/radiol.14132361](https://doi.org/10.1148/radiol.14132361). A.
24. **[24]** Fortea JI et al. Congestive hepatopathy. *Int J Mol Sci* 2020;21:9420. [doi:10.3390/ijms21249420](https://doi.org/10.3390/ijms21249420). A.
25. **[25]** Llovet JM et al. Hepatocellular carcinoma. *Nat Rev Dis Primers* 2021;7:6. [doi:10.1038/s41572-020-00240-3](https://doi.org/10.1038/s41572-020-00240-3). A. Background, not cited above.

**Ultrasound**

1. **[26]** Ferraioli G, Soares Monteiro LB. Ultrasound-based techniques for the diagnosis of liver steatosis. *World J Gastroenterol* 2019;25:6053-6062. [doi:10.3748/wjg.v25.i40.6053](https://doi.org/10.3748/wjg.v25.i40.6053). A, F.
2. **[27]** Hernaez R et al. Diagnostic accuracy and reliability of ultrasonography for the detection of fatty liver: a meta-analysis. *Hepatology* 2011;54:1082-1090. [doi:10.1002/hep.24452](https://doi.org/10.1002/hep.24452). A.
3. **[28]** Bohte AE et al. The diagnostic accuracy of US, CT, MRI and 1H-MRS for the evaluation of hepatic steatosis compared with liver biopsy: a meta-analysis. *Eur Radiol* 2011;21:87-97. [doi:10.1007/s00330-010-1905-5](https://doi.org/10.1007/s00330-010-1905-5). A.
4. **[29]** Dasarathy S et al. Validity of real time ultrasound in the diagnosis of hepatic steatosis: a prospective study. *J Hepatol* 2009;51:1061-1067. [doi:10.1016/j.jhep.2009.09.001](https://doi.org/10.1016/j.jhep.2009.09.001). A.
5. **[30]** Palmentieri B et al. The role of bright liver echo pattern on ultrasound B-mode examination in the diagnosis of liver steatosis. *Dig Liver Dis* 2006;38:485-489. [doi:10.1016/j.dld.2006.03.021](https://doi.org/10.1016/j.dld.2006.03.021). A.
6. **[31]** Mathiesen UL et al. Increased liver echogenicity at ultrasound examination reflects degree of steatosis but not of fibrosis in asymptomatic patients with mild/moderate abnormalities of liver transaminases. *Dig Liver Dis* 2002;34:516-522. [doi:10.1016/S1590-8658(02)80111-6](https://doi.org/10.1016/S1590-8658(02)80111-6). A.
7. **[32]** Saverymuttu SH, Joseph AE, Maxwell JD. Ultrasound scanning in the detection of hepatic fibrosis and steatosis. *Br Med J (Clin Res Ed)* 1986;292:13-15. [doi:10.1136/bmj.292.6512.13](https://doi.org/10.1136/bmj.292.6512.13). A.
8. **[33]** Saadeh S et al. The utility of radiological imaging in nonalcoholic fatty liver disease. *Gastroenterology* 2002;123:745-750. [doi:10.1053/gast.2002.35354](https://doi.org/10.1053/gast.2002.35354). A.
9. **[34]** Hamaguchi M et al. The severity of ultrasonographic findings in nonalcoholic fatty liver disease reflects the metabolic syndrome and visceral fat accumulation. *Am J Gastroenterol* 2007;102:2708-2715. [doi:10.1111/j.1572-0241.2007.01526.x](https://doi.org/10.1111/j.1572-0241.2007.01526.x). A.
10. **[35]** Ballestri S et al. Ultrasonographic fatty liver indicator, a novel score which rules out NASH and is correlated with metabolic parameters in NAFLD. *Liver Int* 2012;32:1242-1252. [doi:10.1111/j.1478-3231.2012.02804.x](https://doi.org/10.1111/j.1478-3231.2012.02804.x). A.
11. **[36]** Strauss S et al. Interobserver and intraobserver variability in the sonographic assessment of fatty liver. *AJR Am J Roentgenol* 2007;189:W320-W323. [doi:10.2214/AJR.07.2123](https://doi.org/10.2214/AJR.07.2123). A.
12. **[37]** Cengiz M et al. Sonographic assessment of fatty liver: intraobserver and interobserver variability. *Int J Clin Exp Med* 2014;7:5453-5460. [PMCID PMC4307502](https://europepmc.org/article/PMC/PMC4307502) (no DOI in the index). A.
13. **[38]** Hong CW et al. Reader agreement and accuracy of ultrasound features for hepatic steatosis. *Abdom Radiol (NY)* 2019;44:54-64. [doi:10.1007/s00261-018-1683-0](https://doi.org/10.1007/s00261-018-1683-0). A.
14. **[39]** Karlas T et al. Individual patient data meta-analysis of controlled attenuation parameter (CAP) technology for assessing steatosis. *J Hepatol* 2017;66:1022-1030. [doi:10.1016/j.jhep.2016.12.022](https://doi.org/10.1016/j.jhep.2016.12.022). A.
15. **[40]** Fetzer DT et al. Pulse-echo quantitative US biomarkers for liver steatosis: toward technical standardization. *Radiology* 2022;305:265-276. [doi:10.1148/radiol.212808](https://doi.org/10.1148/radiol.212808). A.
16. **[41]** Ferraioli G et al. Quantification of liver fat content with ultrasound: a WFUMB position paper. *Ultrasound Med Biol* 2021;47:2803-2820. [doi:10.1016/j.ultrasmedbio.2021.06.002](https://doi.org/10.1016/j.ultrasmedbio.2021.06.002). A.
17. **[42]** Kurtz AB et al. Ultrasound findings in hepatitis. *Radiology* 1980;136:717-723. [doi:10.1148/radiology.136.3.7403553](https://doi.org/10.1148/radiology.136.3.7403553). A.
18. **[43]** Giorgio A et al. Ultrasound evaluation of uncomplicated and complicated acute viral hepatitis. *J Clin Ultrasound* 1986;14:675-679. [doi:10.1002/jcu.1870140903](https://doi.org/10.1002/jcu.1870140903). A.
19. **[44]** Tchelepi H et al. Sonography of diffuse liver disease. *J Ultrasound Med* 2002;21:1023-1032. [doi:10.7863/jum.2002.21.9.1023](https://doi.org/10.7863/jum.2002.21.9.1023). A.
20. **[45]** Zheng RQ et al. Liver fibrosis in chronic viral hepatitis: an ultrasonographic study. *World J Gastroenterol* 2003;9:2484-2489. [doi:10.3748/wjg.v9.i11.2484](https://doi.org/10.3748/wjg.v9.i11.2484). A.
21. **[46]** Choong CC, Venkatesh SK, Siew EP. Accuracy of routine clinical ultrasound for staging of liver fibrosis. *J Clin Imaging Sci* 2012;2:58. [doi:10.4103/2156-7514.101000](https://doi.org/10.4103/2156-7514.101000). A.
22. **[47]** Colli A et al. Severe liver fibrosis or cirrhosis: accuracy of US for detection: analysis of 300 cases. *Radiology* 2003;227:89-94. [doi:10.1148/radiol.2272020193](https://doi.org/10.1148/radiol.2272020193). A.
23. **[48]** Gaiani S et al. What is the criterion for differentiating chronic hepatitis from compensated cirrhosis? A prospective study comparing ultrasonography and percutaneous liver biopsy. *J Hepatol* 1997;27:979-985. [doi:10.1016/S0168-8278(97)80140-7](https://doi.org/10.1016/S0168-8278(97)80140-7). A.
24. **[49]** Tzartzeva K et al. Surveillance imaging and alpha fetoprotein for early detection of hepatocellular carcinoma in patients with cirrhosis: a meta-analysis. *Gastroenterology* 2018;154:1706-1718. [doi:10.1053/j.gastro.2018.01.064](https://doi.org/10.1053/j.gastro.2018.01.064). A.
25. **[50]** Byra M et al. Transfer learning with deep convolutional neural network for liver steatosis assessment in ultrasound images. *Int J Comput Assist Radiol Surg* 2018;13:1895-1903. [doi:10.1007/s11548-018-1843-2](https://doi.org/10.1007/s11548-018-1843-2). A.
26. **[51]** Han A et al. Noninvasive diagnosis of nonalcoholic fatty liver disease and quantification of liver fat with radiofrequency ultrasound data using one-dimensional convolutional neural networks. *Radiology* 2020;295:342-350. [doi:10.1148/radiol.2020191160](https://doi.org/10.1148/radiol.2020191160). A.
27. **[52]** Lee JH et al. Deep learning with ultrasonography: automated classification of liver fibrosis using a deep convolutional neural network. *Eur Radiol* 2020;30:1264-1273. [doi:10.1007/s00330-019-06407-1](https://doi.org/10.1007/s00330-019-06407-1). A.

**Training methods**

1. **[53]** Frank E, Hall M. A simple approach to ordinal classification. *ECML 2001*, LNCS 2167:145-156. [doi:10.1007/3-540-44795-4_13](https://doi.org/10.1007/3-540-44795-4_13). M.
2. **[54]** Niu Z et al. Ordinal regression with multiple output CNN for age estimation. *CVPR 2016*:4920-4928. [doi:10.1109/CVPR.2016.532](https://doi.org/10.1109/CVPR.2016.532). A.
3. **[55]** Cao W, Mirjalili V, Raschka S. Rank consistent ordinal regression for neural networks with application to age estimation. *Pattern Recognit Lett* 2020;140:325-331. [doi:10.1016/j.patrec.2020.11.008](https://doi.org/10.1016/j.patrec.2020.11.008); [arXiv:1901.07884](https://arxiv.org/abs/1901.07884). A.
4. **[56]** Shi X, Cao W, Raschka S. Deep neural networks for rank-consistent ordinal regression based on conditional probabilities. *Pattern Anal Appl* 2023. [doi:10.1007/s10044-023-01181-9](https://doi.org/10.1007/s10044-023-01181-9); [arXiv:2111.08851](https://arxiv.org/abs/2111.08851). A.
5. **[57]** Díaz R, Marathe A. Soft labels for ordinal regression. *CVPR 2019*:4733-4742. [doi:10.1109/CVPR.2019.00487](https://doi.org/10.1109/CVPR.2019.00487). A.
6. **[58]** Beckham C, Pal C. Unimodal probability distributions for deep ordinal classification. *ICML 2017*. [arXiv:1705.05278](https://arxiv.org/abs/1705.05278). A.
7. **[59]** Geng X. Label distribution learning. *IEEE Trans Knowl Data Eng* 2016;28:1734-1748. [doi:10.1109/TKDE.2016.2545658](https://doi.org/10.1109/TKDE.2016.2545658); [arXiv:1408.6027](https://arxiv.org/abs/1408.6027). A.
8. **[60]** Gao BB et al. Deep label distribution learning with label ambiguity. *IEEE Trans Image Process* 2017;26:2825-2838. [doi:10.1109/TIP.2017.2689998](https://doi.org/10.1109/TIP.2017.2689998); [arXiv:1611.01731](https://arxiv.org/abs/1611.01731). A.
9. **[61]** Cour T, Sapp B, Taskar B. Learning from partial labels. *J Mach Learn Res* 2011;12:1501-1536. [jmlr.org/papers/v12/cour11a.html](https://www.jmlr.org/papers/v12/cour11a.html). A.
10. **[62]** Feng L et al. Provably consistent partial-label learning. *NeurIPS 2020*. [arXiv:2007.08929](https://arxiv.org/abs/2007.08929). A.
11. **[63]** Lv J et al. Progressive identification of true labels for partial-label learning. *ICML 2020*. [arXiv:2002.08053](https://arxiv.org/abs/2002.08053). A.
12. **[64]** Irvin J et al. CheXpert: a large chest radiograph dataset with uncertainty labels and expert comparison. *AAAI 2019*;33:590-597. [doi:10.1609/aaai.v33i01.3301590](https://doi.org/10.1609/aaai.v33i01.3301590); [arXiv:1901.07031](https://arxiv.org/abs/1901.07031). A.
13. **[65]** Pham HH et al. Interpreting chest X-rays via CNNs that exploit hierarchical disease dependencies and uncertainty labels. *Neurocomputing* 2021;437:186-194. [doi:10.1016/j.neucom.2020.03.127](https://doi.org/10.1016/j.neucom.2020.03.127); [arXiv:1911.06475](https://arxiv.org/abs/1911.06475). A.
14. **[66]** Uma AN et al. Learning from disagreement: a survey. *J Artif Intell Res* 2021;72:1385-1470. [doi:10.1613/jair.1.12752](https://doi.org/10.1613/jair.1.12752). A.
15. **[67]** Peterson JC et al. Human uncertainty makes classification more robust. *ICCV 2019*:9616-9625. [doi:10.1109/ICCV.2019.00971](https://doi.org/10.1109/ICCV.2019.00971); [arXiv:1908.07086](https://arxiv.org/abs/1908.07086). A.
16. **[68]** Schmarje L et al. Is one annotation enough? A data-centric image classification benchmark for noisy and ambiguous label estimation. *NeurIPS 2022, Datasets and Benchmarks*. [arXiv:2207.06214](https://arxiv.org/abs/2207.06214). A.
17. **[69]** Guan MY et al. Who said what: modeling individual labelers improves classification. *AAAI 2018*. [arXiv:1703.08774](https://arxiv.org/abs/1703.08774). A.
18. **[70]** Tanno R et al. Learning from noisy labels by regularized estimation of annotator confusion. *CVPR 2019*. [arXiv:1902.03680](https://arxiv.org/abs/1902.03680). A.
19. **[71]** Sudre CH et al. Let's agree to disagree: learning highly debatable multirater labelling. *MICCAI 2019*. [arXiv:1909.01891](https://arxiv.org/abs/1909.01891). A.
20. **[72]** Raghu M et al. Direct uncertainty prediction for medical second opinions. *ICML 2019*. [arXiv:1807.01771](https://arxiv.org/abs/1807.01771). A.
21. **[73]** Krause J et al. Grader variability and the importance of reference standards for evaluating machine learning models for diabetic retinopathy. *Ophthalmology* 2018;125:1264-1272. [doi:10.1016/j.ophtha.2018.01.034](https://doi.org/10.1016/j.ophtha.2018.01.034). A.
22. **[74]** Karimi D et al. Deep learning with noisy labels: exploring techniques and remedies in medical image analysis. *Med Image Anal* 2020;65:101759. [doi:10.1016/j.media.2020.101759](https://doi.org/10.1016/j.media.2020.101759). A.
23. **[75]** Müller R, Kornblith S, Hinton G. When does label smoothing help? *NeurIPS 2019*. [arXiv:1906.02629](https://arxiv.org/abs/1906.02629). A.
24. **[76]** Guo C et al. On calibration of modern neural networks. *ICML 2017*. [arXiv:1706.04599](https://arxiv.org/abs/1706.04599). A.
25. **[77]** Cohen J. Weighted kappa: nominal scale agreement with provision for scaled disagreement or partial credit. *Psychol Bull* 1968;70:213-220. [doi:10.1037/h0026256](https://doi.org/10.1037/h0026256). A (first lines only in the index).
26. **[78]** Fidon L et al. Label-set loss functions for partially supervised segmentation. *MICCAI 2021*. [arXiv:2107.03846](https://arxiv.org/abs/2107.03846). Not looked up here; cited as in DEC-066 (epic 1 task definition), where the project's allowed-class loss comes from.
