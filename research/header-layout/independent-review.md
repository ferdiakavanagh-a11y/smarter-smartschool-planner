# Independent header and tooltip review

**Focused verdict: 8.9/10 — pass, with no unresolved blocker in this change.** This is a review of account placement, responsive header navigation and styled tooltips. It does not rescore the entire application or claim pixel identity with the reference website. The reviewer changed no production source.

The ready graph generation was 2026-11-14T12:05:52Z. Coverage checks reported changed metadata on the relied-on QML paths and partial parsing in Main/Surface; exact source reads were used for the header, tooltip component, Surface material and converted tooltip call sites. The responsive native fixture was inspected rather than treating graph coverage as proof of behavior.

## Evidence and findings

- Account identity is visibly at the left in native captures at 760, 1000 and 1600 logical pixels, with text scales 1 and 1.35. Long Dutch account names truncate before the navigation instead of displacing the actions. The initial matches the displayed account fixture.
- Narrow headers replace the five separate navigation labels with one clearly indicated menu. The open menu shows all five readable destinations and the selected page. The fixture uses actual pointer clicks to open the menu and select every destination, then checks the resulting section; it also checks action bounds against the window controls.
- The wide header retains the individual labels. Inspected 1600/1.35 and compact 760/1.35 captures show legible labels and separated Search, Settings, Sync, replacements and window controls. Existing immediate hover/press feedback remains.
- The first tooltip capture exposed an evidence defect: a QML visible flag passed while no tooltip was painted. That was reported and held acceptance. The parent traced this to the test omitting the shipped runtime's basic render loop and d3d11 settings, rather than a confirmed shipped application defect. The fixture now matches qml_app/main.py and checks opened, opacity and actual content bounds. The original tooltip fade/scale transitions remain in production source.
- The refreshed tooltip-smartschool-light/dark and tooltip-glass-light/dark images from the production-renderer rerun all show the actual Instellingen label below the top-edge control, fully inside the viewport. Padding and rounded material match their mode. Smartschool remains opaque; Liquid Glass uses the shared glass surface. The converted editor and message action call sites use the same component and plain text rendering. Truncated account labels also use this component to reveal the full name on hover.

## Scores

|Area|Score|Reason|
|---|---:|---|
|Account placement and hierarchy|9.0|Identity stays left and does not compete with actions; long-name fixture remains usable.|
|Responsive navigation|8.8|Narrow menu preserves access to all destinations without squeezing labels; wide labels remain available.|
|Feedback and action reachability|9.0|Existing direct press feedback remains; native pointer navigation checks and bounds assertions cover the changed layout.|
|Tooltip material and placement|8.8|All four mode/scheme captures visibly render correctly, including top-edge fallback; the production-renderer fixture confirms opened and full opacity.|

The equally weighted score rounds to 8.9. Tooltip motion is restrained: 160ms opacity and 180ms scale from0.96, with a100ms exit; reduced motion sets durations to zero. The final native fixture confirms completion under the shipped renderer settings. This follows the applicable feedback, consistency and restraint principles without imposing glass material on Smartschool.

## Limits

The reviewer independently inspected source, test assertions and captured output; the parent ran the native fixture. No live send/sync, screen-reader certification, every operating-system scale or every hover target was exercised in this focused review. Existing planner body overflow uses horizontal scrolling and is outside this header change. A low-contrast dark Smartschool planner search placeholder was separately reported as an existing body issue; it does not affect the reviewed header or tooltip label.
