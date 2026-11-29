# Independent header, sync and results review

**Final scoped verdict: 8.8/10 — pass. No unresolved blocker found in the reviewed fixes.**

Final evidence inspected on19 November2026. This reviews the requested single-row header, account name handling, sync parity and Smartschool results refinement. It does not rescore the whole application or certify every unseen state. The reviewer changed no production source.

|Area|Score|Result|
|---|---:|---|
|Single-row header|8.7|All five destinations stay beside identity/actions at the inspected widths and100/135% text. Compact labels save space while full tooltips and accessible names remain. No dropdown or second navigation row is used.|
|Sync parity|9.0|Both modes share panel geometry and motion timing. Smartschool keeps opaque surfaces; Liquid Glass retains its material. Activity stops for reduced motion, inactive/hidden rendering and idle work.|
|Account name handling|8.8|Snake-case and camelCase structured names, SDK objects and strings are handled without displaying invalid objects as names. Missing data uses Your account/Je account and?, avoiding the unrelated Settings-group translation.|
|Smartschool results|8.7|Rounded cards and restrained local feedback improve coherence. Scores appear immediately and remain exact. The confirmed compact pane overflow and filter-label clipping are resolved in the final image.|

The equally weighted score rounds to8.8.

## Evidence and correction

Inspected the [760px/135% English header](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/single-bar/760-1.35.png>) and [Dutch long-name header](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/single-bar/dutch-long-name-760.png>), alongside source and the native size/scale fixture. The fixture checks a common vertical center with the account avatar, full label fit, non-overlap, window-control separation and actual clicks on all five destinations. This verifies a single row rather than merely five buttons somewhere onscreen.

Inspected sync references in both modes, schemes and representative text scales, including [opaque Smartschool](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/sync-parity/smartschool-light-1.35.png>) and [Glass](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/sync-parity/glass-dark-1.35.png>). The isolated native fixture compares identical geometry, rendered activity frames and exact durations: orbit2400ms, dialog glyph1800ms, track1600ms, and the shared200/240ms entry and140ms exit. The final app capture also checks both header spinners at900ms and their reduced-motion/idle gates. These are per-component parity claims across modes, not a claim that all spinners have the same speed.

The first compact results image showed cards extending past the list-pane divider. Source inspection confirmed toolbar minimum widths were forcing a307px list into a284px pane. Shrinkable filter controls and a shrinkable text column now keep the list, filters and rows inside the pane. The final [760px/135% image](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/header-sync-results/results-compact135-final-review-nov19.png>) also shows the complete default filter labels and both dropdown arrows. The [desktop image](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/header-sync-results/results-desktop-review-nov19.png>) remains clear.

The results test now checks actual pane containment at760px/100% and135%, a real pointer press and selection fade, and keyboard Space selection with immediate full opacity. Additional checks cover interruption, popup reopening from its current presentation value, reduced motion, filters and unchanged grade values. Source gates the added motion to Smartschool grade views; the existing Liquid Glass and LVS workflows remain outside that animation path.

## Validation and limits

Independently reran **12 account-name/bootstrap/palette unit checks after camelCase support**; all passed. Inspected the parent/worker native tests, their source and fresh capture manifests, which report zero QML warnings. The parent coordinated GUI execution; this reviewer inspected its evidence without starting a competing app instance.

Codebase-memory coverage was checked for Main, SyncProgress, ResultsLvsView, backend and sync. Its generation was2026-11-16T00:11:10Z with changed metadata and partial QML coverage. Exact current source and native evidence were used instead of assuming index completeness.

**An already blank cached account name still requires a future successful sync before the real name can appear.** The fallback is correct in the meantime; no live authentication or sync was performed to establish that the real account name has already refreshed. Live sending/scheduling, packaged-executable behavior, exhaustive accessibility and every hardware/content combination were not tested. This is a scoped pass, not a bug-free guarantee for the entire app.
