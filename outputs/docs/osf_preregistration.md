# OSF Preregistration — v2 (OSF Prereg template structure)

Text is aligned with `outputs/docs/analysis_plan_v2.1.md` (**v2.1**, 2026-11-15), which is attached
to the registration.

**Relation to the earlier registration, and timing of this one.** A first preregistration of
this study (https://osf.io/d7e2g, 2026-09-16) described a design in which the assisting models
were eight SegFormer-B1 networks trained on 100–2500 images and three annotators followed a 3×9
Latin square. Before any annotator data were collected, the assisting model was replaced by a
few-shot approach (SAM2 decoder-LoRA checkpoints trained sequentially, one epoch per added
annotation), which changes the manipulated variable (number of annotated images n = 1…128
instead of training-set size 100–2500), the assignment scheme and the primary/co-primary
analyses. The design registered in d7e2g was never run; d7e2g is superseded and will be cited as
such. All statements below refer to the new design only.

The new design and its analysis plan (v2.0, six annotators) were written on 2026-09-19 and
committed to the study's git repository on 2026-10-11 (commit `ce19d7a`), one day before the
first study session, but through an oversight they were not registered on OSF. **This
registration is therefore made after three of the six planned annotators (R1–R3) completed
data collection (2026-10-12 to 2026-10-19) and before the remaining three (R4–R6) start their
study sessions.** No condition-wise outcome (time, ASSD or effort by n, or manual vs proposal)
has been tabulated; everything that was looked at is listed under "Existing data". Design,
hypotheses, outcomes and models are unchanged from v2.0; the five changes are (1) this
disclosure, (2) the non-inferiority margins, now fixed, (3) a cohort sensitivity analysis
(R1–R3 vs R4–R6), (4) an image-difficulty covariate sensitivity analysis, and (5) an explicit
rule for the case that fewer than six annotators finish.

---

## Title
How many annotations does a few-shot segmentation model need before it helps its annotators?
A blinded, within-subject, dose–response study of human-in-the-loop annotation efficiency and
quality versus the number of images the assisting model has learned from (n-shot SAM2 decoder-LoRA)

## Authors
Yoshiyuki Kitaguchi — Department of Ophthalmology, The University of Osaka Graduate School of Medicine.
ORCID: 0000-0002-0135-9715

## Description
Human-in-the-loop (HITL) annotation — correcting a model's proposal instead of drawing from
scratch — is assumed to save effort once the model is "good enough", but how many annotated
images a continually-learning few-shot model must have seen before its proposals reduce human
effort, where the benefit saturates, and whether proposals compromise quality (anchoring), have
not been measured under blinding. We will present proposals from FIXED checkpoints of a
structure-specific SAM2.1 mask-decoder LoRA that was trained sequentially, one epoch per added
annotated image, after n = 1, 2, 4, 8, 16, 32, 64 and 128 images (three independent training
orders), mixed at random with manual (no-proposal) items, to six annotators blind to n. Task:
three-structure segmentation (eyelid fissure incl. caruncle as a polygon; iris and pupil as
rotated amodal ellipses) of external eye photographs. We also test whether the proposal's
precomputed distance to the reference annotation (a "backward simulation" of correction cost)
predicts measured human effort.

## Hypotheses
- H1 (efficiency, primary): among proposal items, per-image active annotation time decreases
  with log2(n).
- H2 (quality non-inferiority, co-primary): for each structure, final ASSD to the reference
  annotation is non-inferior to manual annotation for sufficiently large n; tested in a fixed
  sequence from n = 128 downward; we report the smallest n* at which non-inferiority holds.
- H3 (automation bias): the proposal's error carries over to the final annotation (positive
  slope of final ASSD on proposal ASSD after adjusting for the same image's manual ASSD).
- H4 (subjective load): Paas mental-effort ratings decrease with log2(n).
- H5 (proposal quality predicts effort): the precomputed proposal-to-reference distance explains
  annotation time, and the effect of log2(n) is attenuated once it is included.

---

## Study type
Experiment — assistance conditions are assigned to units (image × annotator) by a fixed
rotation scheme; human participants are the annotators; patient images are pre-existing,
de-identified clinical photographs. Not a clinical trial.

## Blinding
- Annotators are blind to n, training-order seed, model and condition: all conditions are mixed
  in random order within every session; none of these fields is ever sent to the client.
- Proposals are precomputed offline and served by lookup, so manual and proposal items have
  identical response latency (no timing side-channel).
- Manual items are recognisable by the absence of a proposal (an intended baseline); n is not.
- Ground truth and accuracy scores are shown only during practice, never during study sessions.
- A post-study questionnaire asks whether annotators noticed quality differences or could guess
  n (manipulation check). Analysts are not blinded.

## Is there any additional blinding in this study?
No.

## Study design
Within-subject, 6 annotators × 9 conditions (manual; proposals after n = 1, 2, 4, 8, 16, 32,
64, 128 annotated images). Twelve condition slots (8 proposal levels + 4 manual slots) and 60
study images in 12 gaze-balanced groups of 5 (3 frontal + 2 peripheral). Annotator a works
group g under slot[(g + 2a) mod 12]; hence every image is annotated by all six annotators
under six distinct slots — manually by exactly two of them and under four different n by the
others. Per annotator: 2 practice sessions (5 images, GT revealed, excluded) → 6 study sessions
of 10 images. Each session contains one image of 10 of the 12 slots (each n-level at most once
per session, 3–4 manual items); the two omitted slots rotate so that every slot is omitted in
exactly one of the six sessions. Presentation order within a session is random. Sessions
unlock strictly in order; no going back. Each (annotator, n) cell has
5 images split 2/2/1 over the three training-order seeds so that every n uses each seed
equally overall (10/10/10).

## Randomization
Image sampling (`scripts/select_study_images.py`, seed 42; frozen file sha256
e53784f921ed5e122061f6c490bc73d45093a4e5740d66be830513428b04d21f), group formation, the
seed split, session composition and presentation order are generated once by
`scripts/prepare_experiment.py` (seed 42). The assignment file is kept off the public
repository (file names embed patient identifiers); its hash is recorded here:
sha256 bcc841d931a6e57d26e3c118794514d96fa01800ee76d39f95e97dfb4cf4deed (experiment.json, 2026-09-20; unchanged since before the first annotator started — R4–R6 use the placeholder slots already contained in it). Proposal file sha256 b0268b2b7a8f18da0d9a94ae99f9258dc8d14d8f6661e401bb4b8b5e4bd8de86 (proposals.json; probability maps are Gaussian-smoothed, sigma 2 px at 512 px, before thresholding — identical for all n); checkpoint manifest and study-pool hashes are embedded in experiment.json.

---

## Existing data
Registration following collection of part of the outcome data and prior to their analysis by
condition. Three of the six annotators (R1–R3; 180 of the planned 360 image-annotations) had
completed all study sessions when this registration was written; R4–R6 had not started a study
session. Also pre-existing: the clinical photographs, their manual reference annotations (CVAT,
one annotator, not a study participant), and the 72 LoRA checkpoints with their evaluation on a
patient-disjoint 200-image set (`outputs/model_eval/summary.csv`, generated 2026-09-19).

## Explanation of existing data
Images and reference annotations were produced for an unrelated segmentation project. The
checkpoints were trained (sequential warm start, 1 epoch per added image, lr 1e-3, LoRA r = 8,
3 patient-stratified random training orders) and evaluated before the annotator study; their
curves informed the choice of n = 1…128 but contain no annotator outcome data. Training orders
and the model-evaluation set exclude every patient of the study image pool (verified by
assertion in `prepare_experiment.py`).

What was looked at in the R1–R3 data before this registration (complete list):
- completion audit: sessions, image counts, condition counts per annotator, presence of all
  three structures and of the effort rating;
- per annotator, pooled over ALL conditions: median and range of mean / per-structure Dice and
  of time per image;
- a list of 12 trials flagged as outliers (pupil Dice < 0.7, or time > 3× the annotator's
  median), with their condition labels;
- an assessment of ellipse rotation (one annotator reported not having rotated ellipses in the
  first half): whether iris/pupil ellipses were rotated and the associated Dice loss, pooled
  over conditions;
- annotator-vs-annotator ASSD on the 20 images that two of R1–R3 annotated manually (used to
  fix the non-inferiority margins; no comparison with the reference, no proposal trials);
- the balance of an assignment-independent image-difficulty index across conditions (computed
  from the precomputed proposals, not from annotator data);
- a developer pilot (30 images, tagged and excluded from analysis) including its condition-wise
  summary, and power simulations that use only pilot values and the margins.
Not looked at, and not to be tabulated until all six annotators have finished: time, ASSD or
effort by n or by manual vs proposal.

Differences between the cohorts: images, assignment file, application, on-screen instructions
and practice sessions are identical. R1–R3 received the drawing conventions (follow the model
answer shown in practice; caruncle is part of the eyelid region; iris at the anatomical limbus;
occluded parts are extrapolated) by e-mail after practice and before their first study session;
R4–R6 receive the same text in the invitation e-mail. That ellipses can be rotated was shown to
R1–R3 only in the in-app tutorial and is additionally stated in the invitation to R4–R6.

## Data collection procedures
Annotators (clinicians / trained annotators, not involved in creating the reference
annotations) work remotely in a browser on a purpose-built web application (FastAPI +
Konva.js). For each image the app records active working time (loading, focus-loss pauses,
confirmation and rating time excluded), clicks, vertex add/move/delete counts (overall and per
structure), shape create/delete counts, mouse travel, undo/redo, zoom/pan, timestamped edit
events, a post-submission Paas 9-point mental-effort rating and the final geometry. Per-class
Dice, IoU, HD95, ASSD and Boundary-F1@2 px against the reference, the change from the proposal,
and the proposal's own precomputed reference metrics are stored server-side. Annotators
complete a background questionnaire before starting and a manipulation-check questionnaire
after finishing. Sessions may be spread over several days.

## Sample size
6 annotators × 60 images = 360 image-annotations (120 manual; 30 per n level; each image has
2 manual and 4 proposal annotations). 180 of these (R1–R3) were collected before registration,
180 (R4–R6) will be collected after it.

## Sample size rationale
Simulation-based power (`scripts/analysis/power_sim.py`, 300 replicates, crossed random
intercepts for annotator and image): with a manual→n=128 time ratio of 0.7 (−5 % per doubling
of n), log-scale residual SD 0.5 and annotator/image SD 0.3, power for H1 is 0.99 (0.67 for a
ratio of 0.8 at SD 0.5; 0.90 at SD 0.4); with a true ASSD difference of 0.3 px, margin 1 px and
residual SD 1 px, power for H2 at n = 128 is 0.96 (0.80 for a true difference of 0.5 px)
(`outputs/analysis/power_sim.csv`, computed 2026-09-19). With the margins now fixed and the
developer-pilot residual SDs, power for H2 at n = 128 with six annotators is 0.98 / 0.66 / 0.26
for the eyelid at a true difference of 0 / 0.3 / 0.5 px (margin 0.65 px, SD 0.76 px). With only
the first four annotators it would be 0.86 (eyelid), 1.00 (iris) and 0.62 (pupil) at a true
difference of 0, and 0.84 for H1 at ratio 0.7, SD 0.5 (`outputs/analysis/power_v2.1/`,
`outputs/analysis/power_v2.1_a4/`). Power for the pupil is therefore expected to be limited
even with six annotators; failure to show non-inferiority will not be interpreted as evidence
of inferiority, and estimates with 95 % CIs are reported for every n. Six annotators were the
number planned in v2.0 and available who had not created the reference annotations.

## Stopping rule
Data collection ends when all six annotators have completed all 6 study sessions. There is no
recruitment deadline and no interim analysis; condition-wise outcomes are not tabulated before
that point. If it becomes impossible to reach six (withdrawal), all annotators who completed
all 60 images are analysed, incomplete annotators are reported descriptively, annotator enters
as a fixed effect, H3 is adjusted with the assignment-independent image-difficulty index instead
of the same-image manual ASSD, and the number and reason are reported as a deviation. That
decision is taken, and dated, before any condition-wise outcome is tabulated.

---

## Manipulated variables
Assistance condition (9 levels): manual (n = 0) or proposal from the checkpoint after n = 1, 2,
4, 8, 16, 32, 64, 128 annotated images (same n for all three structures of an image; training
order seed ∈ {0, 1, 2} balanced). Analysed as log2(n) for proposal items with manual as a
separate baseline.

## Measured variables
Primary: `duration_sec` (active working time per image).
Co-primary quality: per-structure ASSD (px) to the reference annotation.
Secondary effort: total clicks, vertices added/moved/deleted (overall and per structure),
shapes created/deleted, mouse distance, undo count, time to first action, idle time.
Secondary subjective: Paas effort (1–9).
Secondary quality: Dice, IoU, HD95, Boundary-F1@2 px per structure; for iris and pupil the
ellipse-parameter errors used in the iris-localisation / pupillometry literature (centre error
in px, major/minor axis errors, horizontal/vertical diameter errors, major-axis rotation error);
clinical indices MRD1, MRD2 and palpebral fissure height derived from the eyelid outline and
pupil centre, converted to mm with the reference iris horizontal diameter (HVID = 11.7 mm) and
compared with the reference (clinical tolerance ±0.5 mm, descriptive); correction magnitude
(Dice between proposal and final; area change).
Explanatory (precomputed): proposal Dice / ASSD / HD95 / BF@2 px / area difference to the
reference.
Covariates: gaze (frontal/peripheral), order within session, session index, seed, annotator, image.

## Indices
log(duration_sec); log2(n); redraw = shapes_deleted > 0; prop_assd_mean = mean of the three
structures' proposal ASSD.

---

## Statistical models
All mixed models use crossed random intercepts for annotator and image (REML; statsmodels
MixedLM variance components; if the annotator variance degenerates to 0, annotator enters as
a fixed effect — decided a priori). Code: `scripts/analysis/fit_models.py`.
H1 (proposal items): `log(duration_sec) ~ log2(n) + gaze + order_in_session + session_index +
seed + (1|annotator) + (1|image)`; one-sided test of the log2(n) slope < 0, α = 0.05.
Saturation: `a + b·exp(−n/τ)` vs linear-in-log2(n) on per-n means, AIC; n90 with cluster
bootstrap CI. Manual vs each n: 8 pre-specified contrasts (Holm), secondary. Gamma GLMM as
sensitivity for the time distribution. Further sensitivity models: (a) adding the
assignment-independent image-difficulty index (mean over all n and seeds of the precomputed
proposals' log ASSD to the reference, z-scored per structure) as a covariate; (b) adding a
cohort indicator (R1–R3, collected before registration, vs R4–R6) and its interaction with
log2(n); (c) annotator as a fixed effect. The conclusion is drawn from the model on all six
annotators; cohort-specific slopes are reported alongside.
H2 (per structure): `ASSD ~ condition(ref = manual) + gaze + random effects`; non-inferiority
of level n if the one-sided 95 % upper CI bound of (n − manual) < δ_structure. Fixed sequence
n = 128 → 64 → … stopping at the first failure; report n*. Dice (−0.01) and HD95 (+2 px) are
reported as supporting margins. The same sensitivity models (a)–(c) are fitted for the
n = 128 vs manual contrast. H1 → H2 hierarchical; "faster and non-inferior" requires both.
H3: `final ASSD ~ proposal ASSD + gaze + manual ASSD of the same image (mean of the two manual
annotators) + random effects`; slope > 0 indicates carry-over. `redraw ~ log2(n)` logistic
mixed model as a supplement. Sensitivity: the image-difficulty index in place of the same-image
manual ASSD.
H4: `effort ~ log2(n) + gaze + random effects` (linear; cumulative-link as sensitivity).
H5: compare (a) `log(duration) ~ prop_assd_mean + covariates`, (b) `~ log2(n) + covariates`,
(c) both; report the prop_assd_mean coefficient and the attenuation of the log2(n) slope in (c).
Descriptive: inter-annotator agreement on manual items (two annotators per image),
gate-failure rate (ASSD > 2× inter-rater) per n, empty-proposal rate per n, and the model-side
curve (checkpoint Dice/ASSD/HD95/BF@2 px vs n on the patient-disjoint evaluation set).

## Transformations
Natural log of duration_sec; log2 of n. Boundary metrics in native-image pixels.

## Inference criteria
Confirmatory: H1 (one test) then H2 (fixed sequence per structure). Non-inferiority margins
δ_structure = 0.5 × the structure's inter-rater ASSD, i.e. the median annotator-vs-annotator
ASSD on the 20 images that two of R1–R3 annotated manually
(`scripts/analysis/inter_rater_manual.py`): eyelid 0.65 px, iris 3.67 px, pupil 0.89 px
(inter-rater medians 1.30 / 7.35 / 1.78 px). v2.0 had specified 20 developer-vs-reference
images; only 10 were obtained, and variation between the participants themselves describes the
target population better. Only manual-vs-manual comparisons between annotators were used (no
reference, no proposal trials). The margins are fixed here and will not be re-estimated with
the R4–R6 data. All other outcomes: 95 % CIs and nominal p-values, exploratory.

## Data exclusion
Practice sessions and the developer test account are excluded. Aborted sessions are discarded
by the application. If a session was redone, attempt 1 is used (a later attempt only if
attempt 1 is incomplete, reported). Empty proposals (possible at small n) are analysed as
proposal items (they are part of the dose). Sensitivity analysis excludes images with duration
> 5× the annotator-by-condition median or a heartbeat gap > 60 s; the main analysis keeps them.

## Missing data
The application blocks submission unless all three structures are present and the effort
rating is given. Any missing session (withdrawal) is reported and analysed as available-case
within the mixed model.

## Exploratory analysis
Per-structure dose–response (polygon vs ellipse editing), effort-vs-quality curves from
timestamped edit events, gaze effects, within-session learning trends, seed-to-seed variation
of the checkpoints, and the correspondence between the model-side curve and the human-effort
curve.

---

## Other
Code, analysis plan, design rules and the annotator guide are version-controlled
(`https://github.com/ykitaguchi77/HITL_validation_test`, public; to be archived with a DOI at
publication). The v2.0 plan is in commit `ce19d7a` (2026-10-11). Patient images, the assignment file, the
proposal file and raw results are not shared publicly (file names embed patient identifiers);
de-identified per-image result tables will be shared at publication subject to ethics approval.
Ethics: Institutional Review Board of Osaka University Hospital (大阪大学医学部附属病院 倫理審査委員会),
approval No. 19492-7, approved 20 September 2022.
Superseded registration: https://osf.io/d7e2g (design changed before data collection; see top).
Embargo: none (public immediately).

---

## Registration record
- v1 (superseded): https://osf.io/d7e2g (2026-09-16 19:30 JST; associated project https://osf.io/awgqf)
- v2: https://osf.io/2fpw5 (registered 2026-11-15 15:17 UTC = 2026-11-16 00:17 JST; public
  immediately, no embargo; DOI 10.17605/OSF.IO/2FPW5; registered from project https://osf.io/awgqf).
  The attached `analysis_plan_v2.1.md` has sha256
  56458da465db986b53a027a239a999951f3d5fd37a0fa9d28b4c6d6afc873bd2 (the working-tree file of
  commit `f36f910`; it has not been edited since, so that it stays identical to the registered file).

## Entries made in the OSF form that differ from the text above
The registered text is the one on OSF. The OSF form (template revised since v1) asked for a few
items that the text above did not contain, and some sentences were added while filling it in
(2026-11-15). They are listed here so that this file and the registration say the same thing.

Multiple-choice items:
- Foreknowledge of data or evidence: "Authors have observed the data, but have not performed the
  proposed analyses." ("Existing data" and "Explanation of existing data" above were entered
  under "Explanation of foreknowledge and managing unintended influences", followed by:
  "Managing unintended influences: design, hypotheses, outcomes and models are those of the v2.0
  plan committed to the public git repository (commit ce19d7a, 2026-10-11) before the first
  study session. The only analysis decision informed by R1–R3 data is the value of the
  non-inferiority margins (manual-vs-manual agreement between annotators); they are fixed here
  and will not be re-estimated. A cohort sensitivity analysis (R1–R3 vs R4–R6) is pre-specified.")
- Study type: "Randomized Experiment".
- Intention for causal interpretation: "Direct inference on causal relationship(s)".
- Blinding of experimental treatments: "Subjects will not be aware of the assigned treatment
  during data collection" (only this option; analysts are not blinded).

Sentences added in the form:
- Study design: "The full analysis plan (v2.1, 2026-11-15, in Japanese) is attached to this
  question (analysis_plan_v2.1.md) and is version-controlled in the study repository
  https://github.com/ykitaguchi77/HITL_validation_test (outputs/docs/analysis_plan_v2.1.md,
  commit f36f910). The English source text from which this registration was filled in is
  outputs/docs/osf_preregistration.md in the same repository. The attached plan is the more
  detailed document; it and this registration are meant to say the same thing."
- Randomization: "The assignment of condition slots to (annotator, image group) follows the
  fixed rotation slot[(g + 2a) mod 12]."
- Data collection procedures: "Study images: 60 pre-existing, de-identified external eye
  photographs sampled once from the study pool (seed 42), in 12 gaze-balanced groups of 5
  (3 frontal + 2 peripheral); no patient of the study pool was used to train or evaluate the
  assisting checkpoints. Status at registration: R1–R3 completed all sessions between 2026-10-12
  and 2026-10-19; R4–R6 start after this registration, with the same images, assignment file,
  application, on-screen instructions and practice sessions."
- Starting and stopping rules: "Data collection started on 2026-10-12 (first study session of
  the first annotator)".
- Measured variables, covariates: "cohort (R1–R3 vs R4–R6) and the assignment-independent
  image-difficulty index (sensitivity analyses only)".
- Indices: "Image-difficulty index (sensitivity analyses) = mean over all n and seeds of the
  precomputed proposals' log ASSD to the reference, z-scored per structure; it does not depend
  on the assignment or on annotator data."
- Transformations: "Condition is coded as a 9-level factor with manual as the reference level
  (H2); gaze as frontal vs peripheral; seed as a 3-level factor."
- Inference criteria: "H1 (one test, one-sided α = 0.05)".
- Data inclusion and exclusion: "The 12 trials flagged as outliers before registration (see
  'Explanation of foreknowledge') are kept in the main analysis."
- Other: "the v2.1 plan attached here is in commit f36f910 (2026-11-15), together with the
  English source text of this registration (outputs/docs/osf_preregistration.md)." and "The file
  analysis_plan.md (v1.0) in the associated project belongs to that superseded registration and
  does not apply to this one."

Metadata: license CC0 1.0 Universal; subjects Ophthalmology, Artificial Intelligence and
Robotics; tags annotation efficiency, automation bias, human-in-the-loop, multi-reader
multi-case, ophthalmology, segmentation.
