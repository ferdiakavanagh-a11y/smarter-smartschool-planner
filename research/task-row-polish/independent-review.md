# Independent T04 review

**Focused verdict: 8.8/10 — pass. No unresolved blocker found in the reviewed task-row polish.**

This review covers only the approved compact Smartschool rows, quieter secondary text and note previews in PlannerView.qml and TaskCollectionSheet.qml. It does not reassess the dedicated Tasks page, setup geometry or the other audit choices. No production source was changed by this reviewer.

- **Density:** Native desktop before/after captures show rows becoming more compact without shrinking the course or task title. Measured rows without a note decrease from98 to89 logical pixels; the noted row decreases from118 to107. Primary text remains15px at100%.
- **Hierarchy:** The note is still present and explicitly labelled Notitie, with its original text preserved. Neutral upright text is calmer than the previous orange italic line. Dates and instruction previews are quieter while remaining readable in the inspected images; warning/status indicators retain their separate semantic treatment.
- **Compact layout:** The added scrolled760×600/135% capture shows the actual noted task row, not just the week graph. Title, preview, dates and note fit without overlapping completion, pin or Focus controls. Recorded bounds place every action onscreen. The completion target remains36×36 even though the visible box is smaller.
- **Collections:** Missed and completed rows use consistent spacing. The compact missed collection keeps checkbox, title, date and Details separated; the completed collection retains its checked state and Details action.
- **Behavior:** Source retains completion, keyboard completion, Undo, pin, Focus, note editing and collection Details handlers. The Liquid Glass branches retain their previous styling values. These are bounded source findings, not a claim that every application feature was exercised.

## Evidence

[Before desktop](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/task-row-polish/before/tasks-desktop.png>) · [After desktop](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/task-row-polish/after/tasks-desktop.png>) · [Actual compact task rows](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/task-row-polish/after/tasks-compact135-rows.png>) · [Compact missed rows](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/task-row-polish/after/missed-compact135.png>) · [Completed row](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/task-row-polish/after/completed-desktop.png>) · [Bounds and measurements](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/task-row-polish/after/manifest.json>).

The original [website student-card reference](</C:/Users/ferdi/OneDrive/Documents/ChatGPT/smarter smartschool planner/research/smartschool-ui/website/28-student-card-desktop.jpg>) supplies compact upcoming-work context. It is a different page with a washed-out capture, so it is not used for exact contrast or a whole-page fidelity score. The app's dedicated workflow and controls remain deliberate.

## Validation and limits

The parent-run native motion regression passed in both appearances with75 frame samples each, retaining its original persistence, corner/reflow, rapid Undo, Missed/Completed identity/restore and reduced-motion assertions. Three collection unit checks also passed. The initial collection-click failure was traced to the test mapping coordinates before pending popup layout had been polished; its helper now requests a native frame before mapping input. Assertions and timing requirements were not weakened, and this required no application behavior change. Capture manifests report zero QML warnings.

Codebase-memory coverage was checked for both changed files and TaskCheck at generation2026-11-14T21:49:29Z. Metadata was changed and row/collection files were partially parsed; exact current row, collection and checkbox source was read. The reviewer independently inspected source and native images; the parent executed the GUI and collection regression runs.

The8.8 score reflects density, readable hierarchy, retained affordances and the compact layout. It is not a full accessibility or bug-free certification. Live sync/send, every text-length case and every display configuration were not tested. Native visual comparison here uses light mode; the existing theme colors and the unchanged36px completion hit target were checked in source.
