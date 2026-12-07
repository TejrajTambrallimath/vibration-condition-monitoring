# File Authority Index

**Purpose:** Tell people and AI tools exactly which repository materials are authoritative, supporting, legacy or unverified.
**Last reviewed:** 2026-12-07
**Project:** Vibration-Based Condition Monitoring of Rotating Machinery Using Embedded Systems and Machine Learning.

## Start here — mandatory reading order

1. `PROJECT_MASTER_RECORD.md` — authoritative scope and verified project facts.
2. `FILE_AUTHORITY_INDEX.md` — this file; identifies which files are final and how to use them.
3. `REPORT_GENERATION_GUIDE.md` — instructions for generating reports and other academic documents.
4. `REPOSITORY_STATUS.md` — unresolved verification items and repository audit status.
5. The relevant source files, raw recordings, result CSVs and research records listed below.

## Authority rules

- The existing `final_implementation/` directory is the canonical location for the final November 2026 implementation, final recordings, results and deployed model.
- The root-level project records are authoritative documentation unless explicitly marked otherwise.
- The root-level earlier development scripts, datasets and model/results folders are historical development material unless a file is explicitly listed as final below.
- `research/` is the research-literature area. Research methods are not evidence that those methods were implemented in this project.
- College templates and formatting guides are not implementation evidence. Use them only when the user separately provides/selects them for formatting.
- A file being present in the repository does not automatically make it final or verified.
- If a file conflicts with the Project Master Record or this index, report the conflict. Do not silently choose a value.

## Classification labels

| Label | Meaning | Permitted use |
|---|---|---|
| FINAL | Approved final implementation/evidence for the current project | Primary source for implementation and report claims |
| AUTHORITATIVE | Approved project facts and instructions | Primary source for scope and factual descriptions |
| SUPPORTING | Genuine supporting material, research or evidence | Use with appropriate context and citations |
| LEGACY | Earlier experiment, development version or superseded material | Historical context only; never present as final |
| UNVERIFIED | Requires a check against hardware, source, original paper or experiment | Do not state as established fact |

## Authoritative project records

| Path | Status | Use |
|---|---|---|
| `PROJECT_MASTER_RECORD.md` | AUTHORITATIVE | Single source of truth for project scope, hardware facts, dataset, features, model settings, results and limitations |
| `PROJECT_FACTS.md` | AUTHORITATIVE / quick reference | Concise fact lookup; defer to master record if conflict |
| `PROJECT_TECHNICAL_ANALYSIS.md` | SUPPORTING | Technical analysis and interpretation |
| `EVIDENCE_INDEX.md` | SUPPORTING | Claim-to-evidence mapping |
| `REPOSITORY_STATUS.md` | AUTHORITATIVE status record | Known gaps, verification status and audit history |
| `AI_CONTEXT.md` | AUTHORITATIVE instructions | Rules for AI assistants using the repository |
| `REPORT_GENERATION_GUIDE.md` | AUTHORITATIVE instructions | Rules and workflow for producing academic documents |

## Final implementation — canonical directory

All paths below are relative to `final_implementation/`.

| Path | Status | Use in report |
|---|---|---|
| `README.md` | FINAL | Final implementation overview |
| `ARCHITECTURE.md` | FINAL | Actual system architecture and workflow |
| `SETUP.md` | FINAL | Reproduction/setup instructions; hardware compatibility still requires target-Pi verification |
| `requirements.txt` | FINAL | Python package requirements |
| `extract_final_features.py` | FINAL | Extracts six features from the six final recordings |
| `train_final_models.py` | FINAL | Compares Decision Tree, Random Forest and SVM with recording-wise LOGO validation |
| `save_final_rf_model.py` | FINAL | Refits and saves the final Random Forest |
| `live_vibration_monitor_final.py` | FINAL | Live Raspberry Pi vibration inference and output |
| `lcd.py` | FINAL | 16×2 LCD GPIO driver |
| `motor/controller.py`, `motor/motor.py` | FINAL | Motor control modules; inspect source before describing detailed electrical behaviour |
| `mpu6050/reader.py` | FINAL | I²C three-axis sensor reader |
| `recordings/*.csv` | FINAL | Six raw 30%-PWM November 21, 2026 recordings |
| `results/final_vibration_features.csv` | FINAL | Six-feature dataset (360 windows) |
| `results/model_comparison.csv` | FINAL | Final grouped-validation comparison |
| `results/*predictions*.csv`, `results/*confusion*.csv` | FINAL | Per-model validation evidence |
| `ml_model/final_vibration_condition_rf.pkl` | FINAL | Model artifact intended for live inference; target-Pi loading compatibility remains to be verified |
| `diagrams/*.png` | SUPPORTING / DRAFT | Five explanatory PNG diagrams; hardware interfacing diagram is not a verified wiring schematic |
| `hardware_photos/*.jpeg` | SUPPORTING | Six genuine user-supplied photographs of the prototype and LCD outputs; not proof of every electrical connection or performance metric |
| `circuit_diagrams/` | PENDING VERIFIED ASSETS | Store final connection diagram and, if available, editable source after physical wiring verification |

The canonical final dataset contains six recordings (three NORMAL, three ABNORMAL), 6,000 samples each, 36,000 raw samples total. Non-overlapping 100-sample windows yield 360 feature windows (180 per class).

## Research library

| Path | Status | Use |
|---|---|---|
| `research/SELECTED_18_PAPERS_REGISTER.md` | SUPPORTING / bibliography register | Recovered locked 18-paper list; DOI/source links included where verified; not a full-text PDF collection and some metadata remains unverified |\n| `research/BASE_PAPER.md` | SUPPORTING | Primary base-paper analysis; verify paper claims against the original source |
| `research/IEEE_COMPARISON_01.md` | SUPPORTING | IEEE conference comparison |
| `research/IEEE_COMPARISON_02.md` | SUPPORTING | IEEE journal comparison |
| `research/LITERATURE_REVIEW.md` | SUPPORTING / draft | Current comparison of six sufficiently verified papers; not a complete verified 18-paper bibliography |
| `research/RESEARCH_GAP_AND_CONTRIBUTION.md` | SUPPORTING | Defensible research gap and contribution |
| `research/README.md` | AUTHORITATIVE instructions | Research verification and use rules |

**Important:** The previously locked 18-paper selection is now preserved in `research/SELECTED_18_PAPERS_REGISTER.md`. Several entries still require metadata/DOI confirmation, and the original full-text PDFs were not present in the repository. Do not claim all 18 full texts have been uploaded or fully reviewed.

## Legacy / earlier development material

Earlier scripts, datasets and result/model folders outside `final_implementation/` are LEGACY unless explicitly reclassified after file-by-file comparison. Examples include earlier root-level Python scripts and earlier `data/`, `results/` or `ml_model/` content.

Use legacy material only to understand development history or to trace a decision. Do not use it as the final dataset, final model, final metric source or final live implementation without explicit verification.

Do not delete or relocate legacy files merely to make the repository look clean. Preserve history; add an explicit label or archive index before any bulk move.

## Unverified items that must remain disclosed

1. MPU-6050 silicon identity: board marking is GY-521/MPU-6050; an earlier WHO_AM_I note conflicts and the final reader does not verify identity.
2. Physical GPIO/power wiring: software pin assignments are known, but complete physical wiring must be checked against the assembled hardware.
3. Model artifact: saved file exists; loading/compatibility on the actual Raspberry Pi and exact package versions remain to be tested.
4. Hardware interfacing diagram: uploaded explanatory draft must be checked against the physical wiring before it is called a verified circuit schematic.
5. Original 18-paper bibliography: complete author/venue/DOI and paper-content reconciliation remains pending.

## Rule for changing a classification

Only change a file from LEGACY or UNVERIFIED to FINAL after inspecting its content and confirming that it matches the approved hardware, code, dataset and results. Update this index and the repository status in the same documentation change.
