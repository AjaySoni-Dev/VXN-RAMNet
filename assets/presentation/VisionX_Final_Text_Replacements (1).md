# VisionX Final Text Replacements

Evidence and file review: **30 September 2026**. Source deck: `VisionX_SIH26215_Submission_Team_Synexis(5).pptx` (six slides, 16:9). This document supplies exact replacements; the PPTX itself is not changed or included in this nine-file delivery.

## Evidence precedence and audit limits

- **H1 — Current team account in this request:** Pi Zero 2 W, camera and VL53L0X are connected and working. The Pi starts an access point; the Java/XML VisionX Android app scans, connects and verifies state before receiving camera and distance data. YOLOv8s runs as the live mobile detection/integration test, with phone TTS through headphones. The team reports continuous Pi-stream/Android-detection testing for up to approximately one hour. This is implementation evidence supplied by the team, not a hardware session independently reproduced in this review. Device model, app/Pi source, execution logs, frame rate, detection metrics, drop rate, latency and battery/thermal measurements were not supplied.
- **H2 — Current integration scope supplied by the team:** VXN-RAMNet is the intended route-memory/navigation core; mobile integration is in progress. Causal live route decisions, physical turn guidance and the complete route/proximity/fault output policy remain target work. IMU acquisition through the Pi and turn/backtracking sensor fusion are planned. No measured fusion improvement is claimed.
- **R0 — Current repository:** [AjaySoniDev/VXN-RAMNet](https://github.com/AjaySoniDev/VXN-RAMNet), `main` resolved on 30 September 2026 to **762c20abf78dd5c5411671fbe680c0b26c232405**. This matches the historical audit commit; no newer default-branch core was found. Repository code takes precedence over conceptual diagrams.
- **D1/D2 — Supplied documents:** `VisionX_Deep_Report(6).md` and `Defensibility_Research(6).md` were read in full. Their older claims that Android, streaming, distance sensing and TTS are entirely proposed are superseded by H1. Their research limitations and distinction between branch recognition and physical navigation remain applicable. HC-SR04 and bone-conduction output are not asserted as the current fitted sensor/headphones.
- **Photo evidence:** `All_Electronic_Components.jpeg` visibly contains a Pi-format board, camera/ribbon, an HC-SR04-labeled module, a small purple breakout and other loose parts. It is a component inventory photo, not evidence of active wiring, running code or a one-hour test. The purple breakout cannot be identified confidently from the photo alone. The current VL53L0X identity and functioning come from H1; neither the HC-SR04 nor an IMU is added to the demonstrated pipeline based on this image.
- All four standalone SVGs and all six source PPT slides were rendered and inspected. The native PPT image objects contain a later intermediate visual revision than the standalone SVGs. In particular, the deck already shows some Pi/VL53L0X/YOLO updates while its native slide text remains stale. Replace the mapped picture objects in full; do not assume the standalone SVG text equals every embedded raster label.

## Repository evidence and benchmark scope

All repository links below are pinned to the inspected commit.

- **R1 — [src/vxn_ramnet/pipeline/runner.py](https://github.com/AjaySoniDev/VXN-RAMNet/blob/762c20abf78dd5c5411671fbe680c0b26c232405/src/vxn_ramnet/pipeline/runner.py):** Offline learning and query stages; common/junction/branch/backtrack memory; multi-window scoring. BACKTRACK is stored but excluded from the four component scores used for final query classification. Branch labels do not establish physical left/right.
- **R2 — [src/vxn_ramnet/algorithms/decision.py](https://github.com/AjaySoniDev/VXN-RAMNet/blob/762c20abf78dd5c5411671fbe680c0b26c232405/src/vxn_ramnet/algorithms/decision.py):** Known / uncertain / unknown rules use score and branch-gap thresholds. The confidence formula is a heuristic, not a calibrated probability.
- **R3 — [src/vxn_ramnet/algorithms/turnaround.py](https://github.com/AjaySoniDev/VXN-RAMNet/blob/762c20abf78dd5c5411671fbe680c0b26c232405/src/vxn_ramnet/algorithms/turnaround.py):** Reverse-sequence visual turnaround heuristic constrained between inferred junction visits. This is enrollment-time event inference, not live return-to-start guidance.
- **R3 — [src/vxn_ramnet/algorithms/segmentation.py](https://github.com/AjaySoniDev/VXN-RAMNet/blob/762c20abf78dd5c5411671fbe680c0b26c232405/src/vxn_ramnet/algorithms/segmentation.py):** Fixed five-component segmentation, with disjoint and legacy-overlap policies; no arbitrary route graph.
- **R4 — [tests/fixtures/notebook04/expected.json](https://github.com/AjaySoniDev/VXN-RAMNet/blob/762c20abf78dd5c5411671fbe680c0b26c232405/tests/fixtures/notebook04/expected.json):** Expected indices: first junction 60, return junction 193, turnaround 134. Expected query labels: query_route_1 → RIGHT_BRANCH; query_route_2 → LEFT_BRANCH.
- **R4 — [tests/regression/test_notebook04_baseline.py](https://github.com/AjaySoniDev/VXN-RAMNet/blob/762c20abf78dd5c5411671fbe680c0b26c232405/tests/regression/test_notebook04_baseline.py):** Regression test uses saved embeddings with legacy_overlap segmentation and legacy_best window selection. Two fixed query expectations are not a held-out accuracy benchmark and are not evidence for current default-policy superiority.
- **R5 — [docs/evaluation-plan.md](https://github.com/AjaySoniDev/VXN-RAMNet/blob/762c20abf78dd5c5411671fbe680c0b26c232405/docs/evaluation-plan.md):** Evaluation protocol calls for session/route splits, baselines, ablations, accepted error, coverage, unknown-route rejection and runtime measurements. A protocol is not a results table.
- **R6 — [src/vxn_ramnet/reporting/writers.py](https://github.com/AjaySoniDev/VXN-RAMNet/blob/762c20abf78dd5c5411671fbe680c0b26c232405/src/vxn_ramnet/reporting/writers.py):** JSON summary, CSV query results and Markdown run report. Versioned route memory, configuration and manifests are supported by pipeline and memory modules.
- **R6 — [src/vxn_ramnet/vision/encoders/efficientnet.py](https://github.com/AjaySoniDev/VXN-RAMNet/blob/762c20abf78dd5c5411671fbe680c0b26c232405/src/vxn_ramnet/vision/encoders/efficientnet.py):** Frozen tf.keras EfficientNetB0, pooled and normalized embeddings; no new trained neural architecture or confirmed mobile export is implied.

**Benchmark finding:** No held-out aggregate benchmark, route-navigation accuracy table, calibrated confidence result or mobile VXN benchmark was found in the current tree and inspected evidence. The four archived research notebooks have no saved cell outputs. The available numerical regression expectations above are preserved here with their scope, not converted to a “2/2 accuracy” or general navigation claim. Core tests and the hardware pipeline were not rerun in this presentation review. No percentage performance result is added to the visuals.

## Picture-object replacement map

Use the supplied PNGs for predictable PowerPoint rendering. SVGs retain editable vector text and geometry. Replace each existing picture while preserving its aspect ratio; do not stretch it. The existing slide aspect ratio remains 16:9.

| Slide | Existing picture object / media | Supplied source SVG | Replacement SVG / PNG | Layout retained |
|---|---|---|---|---|
| 2 | Shape 18, `VisionX proposed workflow with implemented offline VXN-RAMNet core`; `ppt/media/image5.png` | `Slide_2_Image_1(6).svg` | `VisionX_01_Proposed_Solution.svg` / `.png` | Six-stage circular workflow, central route core, original icons; added explicit current detection branch |
| 3 | Shape 29, `System Architecture: implemented research core and proposed wearable Android integration`; `ppt/media/image8.png` | `Slide_3_Image_1(6).svg` | `VisionX_02_System_Architecture.svg` / `.png` | Four subsystem columns and separate power strip; reflowed to separate current detection from offline core and target integration |
| 3 | Shape 31, `Technology stack: research core and target mobile integration`; `ppt/media/image9.png` | `Slide_3_Image_2(6).svg` | `VisionX_03_Technology_Stack.svg` / `.png` | 1:3 branded stack inventory, original embedded brand assets and attribution |
| 5 | Shape 3, `Picture 2`; `ppt/media/image13.png` | `Slide_5_Image_1(3).svg` | `VisionX_04_Impact_Benefits.svg` / `.png` | Five-row table, social/economic/environmental groups and evidence column |

Slides 2 and 5 also have WDP/HD Photo fallback image relationships. Replace the picture object itself rather than manually swapping only a package image, to avoid retaining a stale fallback. This delivery does not modify PPT package XML.

## Exact PPT text replacements

The tables reproduce text extracted from the PPT’s native DrawingML paragraphs, not text guessed from screenshots. Each locator gives the slide, native shape ID/name and **1-based paragraph number**, counting empty paragraphs. Automatic bullet glyphs and rich-text formatting are not part of the string. Character counts include spaces and punctuation; counts exclude Markdown table escaping and formatting. New text was checked both per paragraph and for the complete native text shape, including its existing paragraph breaks. Keep the existing text-box sizes and paragraph/bullet structure.

**Every changed paragraph is no longer than its own original paragraph.** Unchanged headings, footers and reference labels are inventoried afterward. Slide 3 has no separate explanatory native body copy: the architecture/stack explanations are inside the two picture objects.

### Slide 2

| Text block | Existing text | Replacement text | Characters old → new | Reason for replacement | Evidence / maturity status |
|---|---|---|---:|---|---|
| Shape 15362 / TextBox 8 / ¶2 | VisionX is a proposed aid for blind and low-vision travelers on taught routes. Its offline VXN-RAMNet core compares completed camera videos with saved route memory. | VisionX targets taught-route assistance. Pi-to-Android streaming and spoken detections work. VXN-RAMNet runs offline; its mobile integration is in progress. | 164 → 156 | Updates the product definition with current hardware and preserves the offline/mobile boundary. | H1: implemented team report; R1–R5: offline research; H2: integration in progress |
| Shape 15362 / TextBox 8 / ¶3 | Structured Personal Route Memory: Stores one junction and two learned branches. The core is a constrained research baseline, not a general route planner. | Structured Route Memory: Offline VXN-RAMNet stores common path, junction, two branches and backtrack. Turnaround inference uses a visual heuristic. | 153 → 147 | Names the five implemented components and qualifies turnaround inference. | R1–R3: implemented research mechanism, constrained topology |
| Shape 15362 / TextBox 8 / ¶4 | Branch-Aware Journey Recall: Combines evidence from multiple query windows. Comparative tests must establish whether this improves branch recognition. | Branch-Aware Recall: Combines query-window evidence. Regression fixtures exist; held-out accuracy and gains over simpler baselines remain unproven. | 150 → 147 | Separates regression evidence from scientific evaluation. | R1, R4–R5: implemented scoring; evaluation unvalidated |
| Shape 15362 / TextBox 8 / ¶5 | Evidence-Gated Decisions: Returns Known / Uncertain / Unknown using heuristic thresholds. The target phone policy will reject unavailable data and cancel stale cues. | Evidence-Gated Decisions: Known / Uncertain / Unknown use uncalibrated thresholds. Mobile freshness checks and stale-cue cancellation remain target work. | 165 → 153 | Avoids presenting the future phone fault policy as implemented. | R2: implemented abstention rules; H2: proposed phone policy |
| Shape 15362 / TextBox 8 / ¶6 | Personal Routes Without Installed Markers: Uses no GPS input or installed markers in visual memory. Prior teaching is required. Our focus is explicit branch memory. | Personal Routes: Visual route memory needs no GPS input or installed markers. Prior teaching is required. Initial scope is one junction and two branches. | 164 → 153 | Retains the route prerequisites and bounded topology without claiming novelty. | R1–R3: implemented offline scope |
| Shape 15362 / TextBox 8 / ¶7 | Wearable Capture + Phone-Edge Intelligence: Proposed Pi capture feeds phone reasoning and accessible output. First scope: controlled campus routes, alongside the user’s usual mobility aid. | Working Pi-to-Phone Test: Camera + VL53L0X → Pi hotspot → Android → YOLOv8s → TTS/headphones. Team reports up to ~1 hour of stream/detection testing. VXN mobile integration is in progress. | 188 → 188 | Replaces proposed capture with demonstrated hardware and labels YOLOv8s as the current test. | H1: implemented, team-reported integration test; H2: VXN integration in progress |
| Shape 17 / Title 1 / ¶3 | VXNRAMNet Repo | VXN-RAMNet | 14 → 10 | Corrects the project spelling within the original 14-character link-label budget. | R0: repository identity |

### Slide 3

| Text block | Existing text | Replacement text | Characters old → new | Reason for replacement | Evidence / maturity status |
|---|---|---|---:|---|---|
| Shape 25 / Title 1 / ¶3 | VXNRAMNet Repo | VXN-RAMNet | 14 → 10 | Corrects the project spelling within the original 14-character link-label budget. | R0: repository identity |

### Slide 4

| Text block | Existing text | Replacement text | Characters old → new | Reason for replacement | Evidence / maturity status |
|---|---|---|---:|---|---|
| Shape 50 / Rectangle 49 / ¶2 | Implemented VXN-RAMNet Core: Offline Python builds camera-based route memory with frozen EfficientNetB0 features. CLI, local UI and versioned outputs support inspection. | Implemented Offline Core: VXN-RAMNet builds route memory with frozen EfficientNetB0 features. CLI, Streamlit and versioned NPZ/JSON/CSV/Markdown outputs support review. | 169 → 168 | Preserves the implemented artifact/reporting capability and names its actual execution mode. | R1, R3, R6: implemented offline software |
| Shape 50 / Rectangle 49 / ¶3 | Implemented Wearable → Phone Prototype: Pi Zero 2 W creates a local Wi-Fi AP and streams camera frames + ultrasonic distance to the VisionX Android app for phone-side inference. | Working Pi-to-Phone Test: Pi Zero 2 W starts a Wi-Fi AP. The app verifies connection, receives camera + VL53L0X data, and runs YOLOv8s detections with phone TTS/headphones. | 177 → 172 | Corrects ultrasonic to VL53L0X ToF; distinguishes temporary object detection from route intelligence. | H1: implemented hardware/app, team-reported test |
| Shape 50 / Rectangle 49 / ¶4 | Focused Deployment Scope: Start with one junction and two taught branches. Validate the phone-only baseline first, then add wearable capture if it improves usability. | Live Result: Team reports up to ~1 hour of continuous Pi-to-Android stream/detection testing. Next: integrate VXN-RAMNet and evaluate one junction, two branches. | 166 → 161 | Replaces a stale plan to add wearable capture with the reported result and actual next step. | H1: reported runtime duration, not accuracy; H2: integration work |
| Shape 52 / Rectangle 51 / ¶1 | Scientific Validation: Held-out accuracy, unknown-route rejection and calibration remain unproven. Software tests do not establish navigation reliability. | Research Limits: Regression fixtures do not prove navigation reliability. Held-out accuracy, unknown-route rejection and calibration remain unproven. | 154 → 149 | States the exact available evaluation class. | R4–R5: regression evidence only; scientific validity unestablished |
| Shape 52 / Rectangle 51 / ¶2 | Live Mobile Integration: Completed-video recognition must become causal streaming. Measure capture-to-output latency, memory, battery and heat on a named phone. | VXN Mobile Integration: YOLOv8s tests live detection. Offline route recognition needs causal mobile processing, conversion parity and latency/resource tests. | 160 → 157 | Prevents existing streaming and outstanding route integration from being conflated. | H1: current test; H2/R1: route port in progress, live route runtime target |
| Shape 52 / Rectangle 51 / ¶3 | Assistive Robustness: Similar corridors, blur and lighting changes can mislead matching. Branch A/B do not mean left/right. Live route progress and turn timing remain unresolved. | Assistive Limits: Similar corridors, blur and lighting can confuse matching. Branch A/B are not physical left/right. Route progress, turn timing and IMU fusion are target work. | 178 → 176 | Retains important direction limits and planned IMU status. | R1–R5: code scope; H2: planned fusion and guidance |
| Shape 54 / Rectangle 53 / ¶1 | Controlled Benchmarking: Separate development, calibration and test sessions. Compare single-frame and sequence baselines. Report accepted errors, coverage and unknown false acceptance. | Controlled Evaluation: Separate development, calibration and test sessions. Compare frame and sequence baselines. Report accepted errors, coverage, unknown false acceptance and delay. | 185 → 183 | Keeps the repository evaluation plan concise without inventing results. | R5: proposed evaluation protocol |
| Shape 54 / Rectangle 53 / ¶2 | Validate the Edge Pipeline: Resolve reported CI/cache issues, verify conversion parity, then test transport freshness, bounded queues and recovery. | Validate VXN on Android: Check core CI/cache behavior, conversion parity and sustained latency. Test stream freshness, bounded queues and recovery. | 147 → 147 | Makes this a concrete next-step plan rather than implying live route processing is done. | R1/R5 and H2: planned verification |
| Shape 54 / Rectangle 53 / ¶3 | Fail-Safe + User Validation: Test route, proximity and fault policies, cue cancellation and manual stop before supervised trials with mobility specialists and intended users. | Next-Stage Validation: Test route, proximity and fault policies before supervised user trials. Add a Pi-connected IMU for turn/backtrack fusion, then measure its benefit. | 174 → 170 | Names the sensor location and requires an ablation before any accuracy-improvement claim. | H2: proposed policy, sensor fusion and user validation |
| Shape 60 / TextBox 59 / ¶1 | Campus evaluation → Institutional pilot → Kit + training/support, if validatedPrototype BOM: ₹4.5k–₹6k excl. phone \| Target: Campus accessibility programs \| USP: Taught-route recognition without GPS or installed markers | Campus evaluation → Institutional pilot → Kit + training/support, if validated. Target: campus accessibility programs. Full BOM and support costs need validation. Focus: personal branch memory. | 219 → 193 | Removes an unsupported ₹4.5k–₹6k BOM range and fixes the missing separator before Prototype BOM. | D1/D2: proposed deployment; cost unverified |

### Slide 5

| Text block | Existing text | Replacement text | Characters old → new | Reason for replacement | Evidence / maturity status |
|---|---|---|---:|---|---|
| Shape 45 / TextBox 44 / ¶1 | People with Visual Impairment: Targets clearer confirmation on taught routes while preserving Uncertain / Unknown instead of forced cues. | People with Visual Impairment: Targets taught-route confirmation with explicit Uncertain / Unknown states. User benefit needs trials. | 137 → 133 | Keeps the intended user value distinct from present detection speech. | R2: states implemented offline; user benefit proposed |
| Shape 45 / TextBox 44 / ¶3 | Campuses / Hospitals / Institutions: Supports selected taught routes without GPS or installed markers; enrollment and upkeep required. | Campuses / Hospitals: Proposed pilots on taught routes without GPS or installed markers. Enrollment and maintenance remain necessary. | 134 → 133 | Changes Supports to Proposed pilots so field deployment is not implied. | D1/D2: proposed deployment; R1: route enrollment required |
| Shape 45 / TextBox 44 / ¶5 | Accessibility & Research Teams: Provides an inspectable wearable→phone path for route-memory, abstention and supervised evaluation. | Accessibility & Research Teams: Working Pi-to-phone detection test plus inspectable offline route memory for supervised evaluation. | 131 → 131 | Names the two implemented evidence streams without claiming integrated live navigation. | H1: reported hardware test; R1/R6: offline research artifacts |
| Shape 46 / TextBox 45 / ¶1 | Expected Benefits: Social, Economic & Environmental | Benefits: Social, Economic & Environmental | 51 → 42 | Aligns the slide heading with the qualified impact table. | D1/D2: expected outcomes, unvalidated |
| Shape 52 / TextBox 51 / ¶1 | WHY NOW: At least 2.2B people worldwide have near or distance vision impairment, while indoor navigation remains challenging where GPS is unavailable or unreliable. VisionX targets personally taught routes using visual route memory without GPS input. | WHY NOW: VisionX streams camera and VL53L0X data from a Pi hotspot to Android. YOLOv8s tests live detection; VXN-RAMNet provides offline route memory while mobile integration progresses. User benefit remains to validate. | 250 → 220 | Prioritizes project-specific evidence; removes broad prevalence framing that is not the addressable market. | H1: reported implemented stream; R1: offline core; H2: integration |
| Shape 54 / TextBox 53 / ¶1 | Personal Route Memory: Measure repeat-session recognition on personally taught routes. | Route Memory: Test repeat-session recognition on one junction and two taught branches. | 86 → 86 | Sets the precise evaluation topology. | R5: proposed held-out evaluation |
| Shape 54 / TextBox 53 / ¶3 | Journey Evidence: Compare temporal branch evidence with simpler baselines; measure branch errors and delay. | Journey Evidence: Compare branch errors and delay against frame/sequence baselines; test mobile parity. | 107 → 103 | Makes comparisons and the mobile gap explicit. | R5/H2: planned comparative and integration validation |
| Shape 54 / TextBox 53 / ¶5 | Evidence-Gated Decisions: Report accepted error with coverage and unknown-route false acceptance. | Evidence-Gated Decisions: Measure accepted error, coverage and unknown-route false acceptance. | 97 → 94 | Avoids implying these scientific results already exist. | R2: implemented rules; R5: evaluation target |
| Shape 54 / TextBox 53 / ¶7 | Separated Safety Channels: Test route, proximity and fault channels independently, including stale-cue rejection. | Planned Fusion: Test Pi-connected IMU turn/backtrack evidence; validate proximity, fault and stale-cue policies. | 113 → 112 | Adds planned IMU fusion while retaining independent output-policy testing. | H2: proposed sensor fusion and phone policy |

### Slide 6

| Text block | Existing text | Replacement text | Characters old → new | Reason for replacement | Evidence / maturity status |
|---|---|---|---:|---|---|
| Shape 19 / Text 4 / ¶1 | Sources support context and methods. VisionX performance and user benefit remain unvalidated. | Live detection is team-reported. Route accuracy and user benefit remain unvalidated. | 93 → 84 | Keeps a consistent distinction between reported integration evidence and unvalidated navigation outcomes. | H1 + R5: evidence boundary |
| Shape 29 / Text 39 / ¶1 | Target implementation | Implementation refs | 21 → 19 | The references now span implemented hardware and target runtime choices. | References, not implementation proof |
| Shape 32 / Text 49 / ¶1 | LiteRT on Android | LiteRT: target | 17 → 14 | Makes the unverified route-inference runtime an option rather than an implemented dependency. | H2: target option only |

## Retained PPT text inventory

These native blocks retain the exact extracted wording, so replacement length equals existing length. This includes submission identity, structural labels and references. Retention of a linked source title does not certify its publication date or independently validate a product capability. No source URLs are changed by this nine-file delivery.

| Slide / shape / paragraph | Existing text = replacement text | Characters | Reason / status |
|---|---|---:|---|
| 1 / 12 / ¶1 | SMART INDIA HACKATHON 2026 | 26 | Preserve submission identity supplied in deck. |
| 1 / 13 / ¶3 | Problem Statement ID – SIH26215 | 31 | Preserve submission identity supplied in deck. |
| 1 / 13 / ¶9 | Problem Statement Title – Student Innovation-Cutting-edge technology in these sectors continues to be in demand. Recent shifts in healthcare trends, growing populations also present an array of opportunities for innovation. | 223 | Preserve submission identity supplied in deck. |
| 1 / 13 / ¶17 | Theme – MedTech / BioTech / HealthTech | 38 | Preserve submission identity supplied in deck. |
| 1 / 13 / ¶20 | PS Category – Hardware | 22 | Preserve submission identity supplied in deck. |
| 1 / 13 / ¶21 | Team ID – 190125 | 16 | Preserve submission identity supplied in deck. |
| 1 / 13 / ¶24 | Team Name – Team Synexis CU-UP | 30 | Preserve submission identity supplied in deck. |
| 2 / 15361 / ¶1 | IDEA: VisionX | 13 | Retain structural/reference wording; no capability upgrade. |
| 2 / 15362 / ¶1 | Proposed Solution | 17 | Retain structural/reference wording; no capability upgrade. |
| 2 / 6 / ¶1 | 2 | 1 | Retain structural/reference wording; no capability upgrade. |
| 2 / 7 / ¶1 | @SIH Idea submission | 20 | Retain structural/reference wording; no capability upgrade. |
| 2 / 10 / ¶1 | Team Synexis CU-UP | 18 | Retain structural/reference wording; no capability upgrade. |
| 2 / 17 / ¶1 | CORE EVIDENCE | 13 | Retain structural/reference wording; no capability upgrade. |
| 3 / 3 / ¶1 | TECHNICAL APPROACH | 18 | Retain structural/reference wording; no capability upgrade. |
| 3 / 11 / ¶1 | 3 | 1 | Retain structural/reference wording; no capability upgrade. |
| 3 / 2 / ¶1 | @SIH Idea submission | 20 | Retain structural/reference wording; no capability upgrade. |
| 3 / 25 / ¶1 | CORE EVIDENCE | 13 | Retain structural/reference wording; no capability upgrade. |
| 3 / 30 / ¶1 | Team Synexis CU-UP | 18 | Retain structural/reference wording; no capability upgrade. |
| 4 / 3 / ¶1 | FEASIBILITY AND VIABILITY | 25 | Retain structural/reference wording; no capability upgrade. |
| 4 / 34 / ¶1 | Proposed | 8 | Retain structural/reference wording; no capability upgrade. |
| 4 / 34 / ¶2 | Business Model | 14 | Retain structural/reference wording; no capability upgrade. |
| 4 / 45 / ¶1 | Feasibility Evidence | 20 | Retain structural/reference wording; no capability upgrade. |
| 4 / 47 / ¶1 | Key Challenges & Risks | 22 | Retain structural/reference wording; no capability upgrade. |
| 4 / 49 / ¶1 | Mitigation & Validation Plan | 28 | Retain structural/reference wording; no capability upgrade. |
| 4 / 58 / ¶1 | Proposed Deployment & Revenue Path | 34 | Retain structural/reference wording; no capability upgrade. |
| 4 / 6 / ¶1 | 4 | 1 | Retain structural/reference wording; no capability upgrade. |
| 4 / 4 / ¶1 | @SIH Idea submission | 20 | Retain structural/reference wording; no capability upgrade. |
| 4 / 10 / ¶1 | Team Synexis CU-UP | 18 | Retain structural/reference wording; no capability upgrade. |
| 5 / 42 / ¶1 | IMPACT AND BENEFITS | 19 | Retain structural/reference wording; no capability upgrade. |
| 5 / 43 / ¶1 | Expected Impact for Intended Users | 34 | Retain structural/reference wording; no capability upgrade. |
| 5 / 44 / ¶1 | Validation Priorities | 21 | Retain structural/reference wording; no capability upgrade. |
| 5 / 49 / ¶1 | 5 | 1 | Retain structural/reference wording; no capability upgrade. |
| 5 / 50 / ¶1 | @SIH Idea submission | 20 | Retain structural/reference wording; no capability upgrade. |
| 5 / 4 / ¶1 | Team Synexis CU-UP | 18 | Retain structural/reference wording; no capability upgrade. |
| 6 / 15 / ¶1 | RESEARCH & REFERENCES | 21 | Retain structural/reference wording; no capability upgrade. |
| 6 / 17 / ¶1 | @SIH Idea submission | 20 | Retain structural/reference wording; no capability upgrade. |
| 6 / 21 / ¶1 | Need & prior art | 16 | Retain structural/reference wording; no capability upgrade. |
| 6 / 22 / ¶1 | WHO: vision impairment (2026) | 29 | Retain structural/reference wording; no capability upgrade. |
| 6 / 23 / ¶1 | Indoor navigation needs (2020) | 30 | Retain structural/reference wording; no capability upgrade. |
| 6 / 24 / ¶1 | Clew: recorded-route retracing | 30 | Retain structural/reference wording; no capability upgrade. |
| 6 / 25 / ¶1 | Route memory & decisions | 24 | Retain structural/reference wording; no capability upgrade. |
| 6 / 26 / ¶1 | SeqSLAM (2012) | 14 | Retain structural/reference wording; no capability upgrade. |
| 6 / 27 / ¶1 | Selective classification (2017) | 31 | Retain structural/reference wording; no capability upgrade. |
| 6 / 28 / ¶1 | Keras EfficientNetB0 | 20 | Retain structural/reference wording; no capability upgrade. |
| 6 / 30 / ¶1 | Raspberry Pi Zero 2 W | 21 | Retain structural/reference wording; no capability upgrade. |
| 6 / 31 / ¶1 | Android offline voices | 22 | Retain structural/reference wording; no capability upgrade. |
| 6 / 33 / ¶1 | Sensors (2020) | 14 | Retain structural/reference wording; no capability upgrade. |
| 6 / 35 / ¶1 | CORE EVIDENCE & PROJECT MATERIALS | 33 | Retain structural/reference wording; no capability upgrade. |
| 6 / 36 / ¶1 | VisionX Core Evidence | 21 | Retain structural/reference wording; no capability upgrade. |
| 6 / 37 / ¶1 | VXN-RAMNet GitHub | 17 | Retain structural/reference wording; no capability upgrade. |
| 6 / 38 / ¶1 | Full References | 15 | Retain structural/reference wording; no capability upgrade. |
| 6 / 39 / ¶1 | Business Model | 14 | Retain structural/reference wording; no capability upgrade. |
| 6 / 40 / ¶1 | 6 | 1 | Retain structural/reference wording; no capability upgrade. |
| 6 / 50 / ¶1 | Team Synexis CU-UP | 18 | Retain structural/reference wording; no capability upgrade. |

## Hyperlink consistency found in the source deck

Slide 2 (shapes 5 and 14) and slide 3 (shapes 17 and 22) still contain active `rId6` hyperlink records pointing to `https://visionx-sih-core-evidence.ajaysoni-dev.chatgpt.site`, alongside visible CORE EVIDENCE links already pointing to `https://visionxassistive.vercel.app/`. While applying the replacements, retarget these remaining legacy links to the Vercel URL (URI length 59 → 36). The repository link already points to `https://github.com/AjaySoniDev/VXN-RAMNet`. Slide 4 business and slide 6 project/reference links also use the Vercel domain. These are PPT relationship findings, not a live destination-availability test. The asset package does not edit the PPT links automatically.

## Text-shape character checks

Counts include original empty paragraphs and one LF between paragraphs. New paragraph counts are identical to the source. Any existing emphasis can be reapplied within the replacement wording; do not enlarge the text or add extra bullet rows to consume the saved space.

| Slide | Native shape ID | Original characters | Replacement characters | Result |
|---|---|---:|---:|---|
| 2 | 15362 | 1007 | 967 | PASS |
| 2 | 17 | 29 | 25 | PASS |
| 3 | 25 | 29 | 25 | PASS |
| 4 | 50 | 515 | 504 | PASS |
| 4 | 52 | 494 | 484 | PASS |
| 4 | 54 | 508 | 502 | PASS |
| 4 | 60 | 219 | 193 | PASS |
| 5 | 45 | 406 | 401 | PASS |
| 5 | 46 | 51 | 42 | PASS |
| 5 | 52 | 250 | 220 | PASS |
| 5 | 54 | 409 | 401 | PASS |
| 6 | 19 | 93 | 84 | PASS |
| 6 | 29 | 21 | 19 | PASS |
| 6 | 32 | 17 | 14 | PASS |

## Final Consistency Check

| Boundary | Consistent treatment in four visuals and PPT replacements |
|---|---|
| Physically implemented hardware | Pi Zero 2 W + camera + VL53L0X. Current implementation is based on the team account; the component photo is not represented as a running-system demonstration. |
| Demonstrated Pi → Wi-Fi → Android streaming | Pi owns the AP and starts it on boot. Android scans/connects/verifies; camera and distance reception follows successful connection. Architecture shows the sequence explicitly. |
| YOLOv8s current mobile test | Temporary live detection/integration model, feeding phone TTS and connected headphones. It is not labeled as final route-navigation intelligence. The approximately one-hour test is team-reported and scoped to streaming/detection. |
| Implemented VXN-RAMNet core | Offline completed-video research pipeline using frozen EfficientNetB0. One junction/two branches, five memory components, visual turnaround heuristic, multi-window branch evidence, heuristic Known / Uncertain / Unknown, versioned artifacts and reports. |
| VXN mobile work | Android integration is in progress. Live causal route inference, mobile parity and route guidance remain target work. Dashed connectors do not imply the live YOLO output already feeds VXN-RAMNet. |
| IMU fusion | Planned Pi-connected turn/backtracking evidence and future sensor fusion. No installed IMU, measured improvement, completed VIO or reliable physical turn estimate is claimed. |
| Future VisionX capability | Route progress, physical turn timing, separate proximity/fault policies, stale-cue cancellation, custom power integration, institutional rollout and user benefit remain proposed or require validation. |
| Scientific scope | Regression expectations and software mechanisms are not navigation accuracy. No held-out performance percentage, safety certification, general route planning, all-day battery or quantified impact is claimed. |

**Visual verification:** Each updated SVG was rendered, inspected individually, corrected and rendered again. Text extents, spacing, connector endpoints, icon meanings and maturity labels were reviewed. All four keep their original aspect ratios and contain embedded assets without external rendering dependencies. The PNGs are 2400×2400 (solution), 2880×1800 (architecture), 1200×3600 (stack), and 2400×939 (benefits). The vector files remain the best source for further scaling.

**Integration note:** This is a verified asset/text replacement package, not an edited PPTX. After placing these assets and text in PowerPoint, check the actual full-slide projection view once more, especially the narrow stack and the benefits table. Image resolution cannot compensate for an overly small picture placement. Preserve the team/problem-statement details shown on slide 1.
