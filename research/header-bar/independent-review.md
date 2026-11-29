# Independent persistent navigation review

**Focused verdict: 8.9/10 — pass. No unresolved blocker found in this header change.** This supersedes the earlier compact-menu acceptance: the current user preference requires visible navigation buttons at every supported width.

Scope: Main.qml header navigation, identity/action placement and retained tooltip behavior. No production source was changed by this reviewer. Parent supplied the codebase-memory coverage result for Main.qml: graph generation2026-11-14T12:13:50Z with changed metadata and partial QML coverage. Exact current source was read for the header and content inset; the revised native fixture was also read.

## Observations

- All five destinations are always visible as a horizontal row. The dropdown and menu are removed. The native760/1000/1600-width captures at text scales1 and1.35 show complete labels without shrinking or ellipsis.
- Wide windows retain the navigation beside the actions. Narrow windows put the same five buttons on a second horizontal row, below identity and actions. This uses more vertical space, but keeps one-click navigation and readable text. The full bar grows to contain that row; the page starts below its actual height and is not covered by it.
- Account identity stays at the left. Dutch long-name captures at760 and1180 logical pixels show safe truncation with all actions still inside the header. The full-name hover tooltip remains available in source.
- Search, Settings, Sync, replacements and window controls remain separate in the inspected captures. Source retains immediate press/hover states and keyboard focus borders. The selected-page background is subtle, consistent with the existing opaque bar; hover can be brighter than selection.
- The retained Smartschool-light and Glass-dark tooltip captures visibly show the readable Instellingen label on the appropriate material. The revised fixture covers all four appearance/scheme combinations using the application's basic/d3d11 renderer settings and checks opened, full opacity and onscreen content bounds.

The parent-run native fixture uses real pointer clicks on all five destinations in all six size/scale combinations and checks the resulting section. It also checks horizontal alignment, button non-overlap, full label fit, onscreen bounds, action/window-control separation and absence of the old compact menu. The parent reports the final run passed with zero QML warnings. The reviewer independently inspected the assertions and native output rather than running a competing GUI instance.

|Area|Score|Basis|
|---|---:|---|
|Persistent navigation and direct access|9.0|All five destinations remain visible and selectable at the tested widths.|
|Responsive layout and readable labels|8.8|Two-row fallback preserves text; page inset follows expanded bar height.|
|Identity, actions and feedback|9.0|Identity remains left; action/control bounds and existing feedback are preserved.|
|Material and tooltip continuity|8.8|Opaque Smartschool bar and themed helper surfaces remain coherent.|

Equal weighting rounds to8.9. This is a focused craft/behavior assessment, not a score for the entire application or a guarantee for every screen state.

Skipped live sync/send, exhaustive screen-reader evaluation, intermediate resize frame profiling and other operating-system scale settings. Supported ordinary window minimum width is760; Focus mode hides this bar. The inspected dense planner continues to use its existing horizontal overflow at narrow sizes. No new body-layout claim is made by this review.
